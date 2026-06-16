from typing import Optional

class ToolError(Exception):
    def __init__(self,  message,code="TOOL_ERROR",details=None):
        self.message=message
        self.code=code
        self.details=details
        super().__init__(message)

class TokenError(Exception):
    def __init__(self,  message,code="TOKEN_OR_CREDENTIALS_ERROR",details=None):
        self.message=message
        self.code=code
        self.details=details
        super().__init__(message)

class ToolNotFoundError(ToolError):
    def __init__(self, tool_name):
        super().__init__(     
            message=f"Tool '{tool_name}' not found",
            code="TOOL_NOT_FOUND",
            details={"tool_name": tool_name}
        )

class GmailToolError(ToolError):
    def __init__(self, code,message: str):
        super().__init__(
            message=message,
            code=code
        )

class TokenNotFoundError(TokenError):
     def __init__(self, code,message: str):
        super().__init__(
            message=message,
            code=code
        )