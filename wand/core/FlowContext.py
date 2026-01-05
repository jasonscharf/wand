from typing import Any, Dict, Optional
import pydantic


class FlowContext(pydantic.BaseModel):
    """
    Per-app context and per-component configuration.
    FlowContext and FlowScheduler do all the work.
    """
    model_config = pydantic.ConfigDict(extra='allow', arbitrary_types_allowed=True)
    
    app_config: Dict[str, Any] = {}
    component_configs: Dict[str, Dict[str, Any]] = {}

    def get_component_config(self, component_id: str) -> Dict[str, Any]:
        return self.component_configs.get(component_id, {})

    def set_component_config(self, component_id: str, config: Dict[str, Any]):
        self.component_configs[component_id] = config

    def send_data(self, port: Any, data: Any):
        """
        Deliver data from a port using registered transports.
        """
        from wand.core.FlowScheduler import FlowScheduler
        if hasattr(self, 'scheduler') and self.scheduler:
            for transport in self.scheduler.transports:
                if transport.source == port:
                    transport.send(data)

    def set_scheduler(self, scheduler: Any):
        self.scheduler = scheduler
