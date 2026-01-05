import yaml
from typing import Dict, Type
from wand.core.models.AppModel import AppModel
from wand.core.models.ComponentModel import ComponentModel
from wand.core.FlowApp import FlowApp
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowContext import FlowContext


class FlowLoader:
    """
    Loads FlowApps from YAML configuration.
    """
    def __init__(self, component_registry: Dict[str, Type[FlowComponent]]):
        self.registry = component_registry

    def load_from_yaml(self, yaml_content: str) -> FlowApp:
        data = yaml.safe_load(yaml_content)
        app_model = AppModel(**data)
        
        context = FlowContext(app_config=app_model.config)
        app = FlowApp(app_model.name, context)

        components = {}
        for comp_model in app_model.components:
            comp = self._instantiate_component(comp_model, context)
            app.add_child(comp)
            components[comp.component_id] = comp

        for conn_model in app_model.connections:
            source_comp = components.get(conn_model.source_component)
            target_comp = components.get(conn_model.target_component)
            
            if source_comp and target_comp:
                source_port = source_comp.ports.get(conn_model.source_port)
                target_port = target_comp.ports.get(conn_model.target_port)
                
                if source_port and target_port:
                    app.connect(source_port, target_port)

        return app

    def _instantiate_component(self, model: ComponentModel, context: FlowContext) -> FlowComponent:
        comp_class = self.registry.get(model.type)
        if not comp_class:
            raise ValueError(f"Component type {model.type} not found in registry")

        context.set_component_config(model.id, model.config)
        comp = comp_class(model.id, context)
        
        for child_model in model.children:
            child = self._instantiate_component(child_model, context)
            comp.add_child(child)
            
        return comp
