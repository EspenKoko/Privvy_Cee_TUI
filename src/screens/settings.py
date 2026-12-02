from __future__ import annotations

from pathlib import Path

from textual.containers import VerticalScroll
from textual.screen import Screen
from textual.widgets import Header, Footer
from textual.app import ComposeResult
from textual.widgets import TabbedContent, TabPane
from textual.binding import Binding
from textual.events import Resize

from src.widgets.application_settings import ApplicationSettings
from src.widgets.server_settings import ServerSettings

class SettingsScreen(Screen):
    """
    Full settings screen: view/edit/delete servers, plus edit app-wide settings.
    Reachable via a keybinding (e.g. Ctrl+S) from the main app.
    """


    BINDINGS = [
            # Binding("escape", "cancel", "Cancel"),
            # Binding("d", "app.dashboard", "Dashboard", show=False, priority=True),
        ]

    CSS_PATH = str(Path(__file__).resolve().parents[1] / "css" / "settings_screen.tcss")

    def on_mount(self) -> None:
        self._update_layout(self.size.width)

    def on_resize(self, event: Resize) -> None:
        self._update_layout(event.size.width)

    def _update_layout(self, screen_width: int) -> None:
        is_narrow = screen_width <= 130
        self.set_class(is_narrow, "narrow")
        if self.is_mounted:
            server_settings = self.query_one(ServerSettings)
            server_settings.set_class(is_narrow, "narrow")
            server_settings.query_one("#settings-body").set_class(is_narrow, "narrow")
            self.query_one(ApplicationSettings).set_class(is_narrow, "narrow")
    
    def compose(self) -> ComposeResult:
        yield Header()
        with TabbedContent(id="settings-tabs"):
            with TabPane("Servers", id="tab-servers"):
                with VerticalScroll(id="server-settings-scroll"):
                    yield ServerSettings()
            with TabPane("App Settings", id="tab-app-settings"):
                yield ApplicationSettings()

        yield Footer()