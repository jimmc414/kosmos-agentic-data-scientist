"""Prompt templates and loading utilities."""

from pathlib import Path
from typing import Optional


def load_prompt(name: str, domain: Optional[str] = None) -> str:
    """
    Load prompt template by name.

    Parameters
    ----------
    name : str
        Prompt name (e.g., 'plan_generator', 'coding_review')
    domain : str, optional
        Optional domain namespace (e.g., 'bioinformatics')

    Returns
    -------
    str
        Prompt template string

    Raises
    ------
    FileNotFoundError
        If the prompt file doesn't exist and no fallback is available
    """
    prompts_dir = Path(__file__).parent

    if domain:
        prompt_path = prompts_dir / "domain" / domain / f"{name}.md"
    else:
        prompt_path = prompts_dir / "base" / f"{name}.md"

    if not prompt_path.exists():
        # Provide helpful error message with available prompts
        available_prompts = []
        base_dir = prompts_dir / "base"
        if base_dir.exists():
            available_prompts = [p.stem for p in base_dir.glob("*.md")]

        error_msg = f"Prompt not found: {prompt_path}"
        if available_prompts:
            error_msg += f"\n\nAvailable base prompts: {', '.join(sorted(available_prompts))}"

        if domain:
            error_msg += f"\n\nNote: You requested domain '{domain}'. Check if the domain directory exists."

        raise FileNotFoundError(error_msg)

    return prompt_path.read_text()


__all__ = ["load_prompt"]
