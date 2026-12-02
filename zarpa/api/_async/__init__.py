# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from .auth import AuthModule
from .chats import GlobalChatsModule
from .altteam import AltTeamModule
from .communities import GlobalCommunitiesModule
from .users import GlobalUsersModule

__all__ = ["AuthModule", "GlobalChatsModule", "AltTeamModule", "GlobalCommunitiesModule", "GlobalUsersModule"]
