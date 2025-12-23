from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage
from webexteamssdk import WebexTeamsAPI


class CiscoWebexTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage]:
        token = self.runtime.credentials.get("api_key")
        room_id = tool_parameters["room_id"]
        is_markdown = tool_parameters["is_markdown"]
        message = tool_parameters["message"]
        is_proxy = tool_parameters["is_proxy"]
        if is_proxy:
            proxy = tool_parameters["proxy"]
        else:
            proxy = None
        webex = WebexTeamsAPI(access_token=token)

        try:
            if is_markdown:
                webex.messages.create(roomId=room_id, markdown=message, proxy=proxy)
            else:
                webex.messages.create(roomId=room_id, text=message, proxy=proxy)
            result = "success"
        except Exception as e:
            message = f"{str(e)}"
            result = "fail"

        yield self.create_text_message(f"{tool_parameters['message']}")
        yield self.create_json_message(
            {
                "is_markdown": str(is_markdown),
                "is_proxy": str(is_proxy),
                "message": message,
                "proxy": proxy,
                "result": result,
                "room_id": room_id,
            }
        )
