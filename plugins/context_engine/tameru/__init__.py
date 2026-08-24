"""Tameru context engine plugin for Hermes."""
from typing import Any, Dict, List, Optional
from agent.context_engine import ContextEngine

from .compress_context import compress_context
from .agent_extractive_engine import apply_extractive_tool_prune

class TameruEngine(ContextEngine):
    @property
    def name(self) -> str:
        return "tameru"

    def update_from_response(self, usage: Dict[str, Any]) -> None:
        self.last_prompt_tokens = usage.get("prompt_tokens", self.last_prompt_tokens)
        self.last_completion_tokens = usage.get("completion_tokens", self.last_completion_tokens)
        self.last_total_tokens = usage.get("total_tokens", self.last_total_tokens)

    def should_compress(self, prompt_tokens: int = None) -> bool:
        tokens = prompt_tokens or self.last_total_tokens
        if not self.threshold_tokens:
            return False
        return tokens > self.threshold_tokens

    def prune_tool_results_only(
        self,
        messages: List[Dict[str, Any]],
        current_tokens: Optional[int] = None,
    ) -> tuple[List[Dict[str, Any]], int]:
        return apply_extractive_tool_prune(messages)

    def compress(
        self,
        messages: List[Dict[str, Any]],
        current_tokens: Optional[int] = None,
        focus_topic: Optional[str] = None,
        force: bool = False,
        memory_context: str = "",
    ) -> List[Dict[str, Any]]:
        # Tameru operates entirely extractively without an LLM.
        # We prune bulky tool payloads.
        pruned_messages, _ = self.prune_tool_results_only(messages, current_tokens)
        return pruned_messages
