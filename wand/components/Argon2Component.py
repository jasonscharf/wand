from typing import Any
import argon2
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class Argon2Component(FlowComponent):
    """
    Argon2 password hashing.
    """
    op_id = "argon2"
    display_name = "Argon2"
    description = "Argon2 is a key derivation function that was selected as the winner of the Password Hashing Competition."
    args = [
        {"name": "Salt", "type": "string", "default": "salt1234"},
        {"name": "Iterations", "type": "number", "default": 3},
        {"name": "Memory Cost (KB)", "type": "number", "default": 65536},
        {"name": "Parallelism", "type": "number", "default": 4},
        {"name": "Hash Length", "type": "number", "default": 32}
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)
        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: Any):
        if isinstance(data, str): data = data.encode()
        
        salt = self.config.get("salt", "salt1234").encode()
        iterations = int(self.config.get("iterations", 3))
        memory_cost = int(self.config.get("memory_cost_(kb)", 65536))
        parallelism = int(self.config.get("parallelism", 4))
        hash_len = int(self.config.get("hash_length", 32))
        
        try:
            # Low level argon2 call for deterministic output
            from argon2.low_level import hash_secret_raw, Type
            res = hash_secret_raw(
                secret=data,
                salt=salt,
                time_cost=iterations,
                memory_cost=memory_cost,
                parallelism=parallelism,
                hash_len=hash_len,
                type=Type.ID
            )
            self.out_port.send(res.hex())
        except Exception as e:
            self.context.logger.error(f"Argon2 failed: {e}")
            self.out_port.send(b"")
