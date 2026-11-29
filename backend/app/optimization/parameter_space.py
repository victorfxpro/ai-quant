from __future__ import annotations

from copy import deepcopy

from app.schemas.optimization import ParameterRange


class ParameterSpaceDiscovery:
    def discover(self, strategy: dict) -> list[ParameterRange]:
        discovered: list[ParameterRange] = []
        self._walk(strategy, "", discovered)
        return discovered

    def _walk(self, value, path: str, discovered: list[ParameterRange]) -> None:
        if isinstance(value, dict):
            for key, nested in value.items():
                next_path = f"{path}.{key}" if path else key
                self._walk(nested, next_path, discovered)
        elif isinstance(value, list):
            for index, nested in enumerate(value):
                next_path = f"{path}[{index}]"
                self._walk(nested, next_path, discovered)
        elif isinstance(value, (int, float)):
            discovered.append(ParameterRange(path=path, kind=type(value).__name__, values=[value]))

    def apply_parameter_set(self, strategy: dict, parameter_set: dict[str, int | float | str | bool]) -> dict:
        updated = deepcopy(strategy)
        for path, value in parameter_set.items():
            self._set_value(updated, path, value)
        return updated

    def _set_value(self, obj, path: str, value) -> None:
        tokens = path.replace("]", "").replace("[", ".").split(".")
        current = obj
        for token in tokens[:-1]:
            if token.isdigit():
                current = current[int(token)]
            else:
                current = current[token]
        last = tokens[-1]
        if last.isdigit():
            current[int(last)] = value
        else:
            current[last] = value
