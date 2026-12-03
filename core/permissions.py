
class PermissionManager:

    PERMISSION_LEVELS = {
        "PUBLIC": 0,
        "AUTHENTICATED": 1,
        "ADMIN": 2
    }

    def check_permission(
        self,
        user_role: str,
        required_permission: str
    ):

        # Check whether user role exists
        if user_role not in self.PERMISSION_LEVELS:
            raise PermissionError(
                f"Invalid user role: {user_role}"
            )

        # Check whether required permission exists
        if required_permission not in self.PERMISSION_LEVELS:
            raise ValueError(
                f"Invalid required permission: {required_permission}"
            )

        user_level = self.PERMISSION_LEVELS[user_role]

        required_level = self.PERMISSION_LEVELS[
            required_permission
        ]

        # Compare permission levels
        if user_level < required_level:
            raise PermissionError(
                "You don't have permission to execute this tool"
            )

        return True
