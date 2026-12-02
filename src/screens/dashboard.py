from pathlib import Path
from textual.message import Message
from textual.screen import Screen
from textual.widgets import Header, Footer
from textual.containers import Container, Horizontal, VerticalScroll
from textual.events import Resize

from src.widgets.host_Panel import HostPanel
from src.widgets.host_Panel_details import HostPanelDetails
from src.widgets.server_panel import ServerPanel
from src.widgets.dashboard_headers import DashboardHeaders

class DashboardScreen(Screen):
    CSS_PATH = str(Path(__file__).resolve().parents[1] / "css" / "dashboard.tcss")

    class RefreshRequested(Message):
        """Request all dashboard panels to reload their data."""

    def on_refresh_requested(self, message: RefreshRequested) -> None:
        self.refresh_data()

    def refresh_data(self) -> None:
        self.app.config_manager.load()
        self.query_one(DashboardHeaders).update_stats()
        self.query_one(HostPanel).refresh_data(force=True)
        self.query_one(HostPanelDetails).refresh_data(force=True)
        self.query_one(ServerPanel).refresh_data(force=True)

    def on_mount(self) -> None:
        self._update_layout(self.size.width)

    def on_resize(self, event: Resize) -> None:
        self._update_layout(event.size.width)

    def _update_layout(self, screen_width: int) -> None:
        is_narrow = screen_width <= 130
        self.set_class(is_narrow, "narrow")
        if self.is_mounted:
            self.query_one(ServerPanel).set_mobile_layout(is_narrow)

    def compose(self):
        yield Header(show_clock=True)
        with VerticalScroll(id="dashboard-content"):
            yield DashboardHeaders(id="dashboard-panel")
            with Horizontal(id="host-summary-row"):
                yield HostPanel(id="host-panel")
                yield HostPanelDetails(id="host-panel-details")
            with Container(id="server-panel-container"):
                yield ServerPanel(id="server-panel")
        yield Footer()