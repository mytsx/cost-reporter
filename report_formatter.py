"""
Report formatting module for cost reporter.
Provides functions to format reports in console table and JSON formats.
"""

import json
from typing import Dict, List, Any
from tabulate import tabulate


def format_currency(amount: float) -> str:
    """
    Format a float amount as USD currency string.

    Args:
        amount: The amount to format

    Returns:
        Formatted currency string (e.g., "$1.23")
    """
    return f"${amount:.4f}"


def format_console_table(summary: Dict[str, Any]) -> str:
    """
    Format summary data as a console-friendly table.

    Args:
        summary: Dictionary containing summary statistics

    Returns:
        Formatted string with tables ready for console output
    """
    output = []

    # Overall Summary
    output.append("\n" + "="*60)
    output.append("COST REPORTER - SESSION SUMMARY")
    output.append("="*60 + "\n")

    overall_data = [
        ["Total Cost", format_currency(summary["total_cost"])],
        ["Total Calls", summary["total_calls"]],
        ["Total Input Tokens", f"{summary['total_input_tokens']:,}"],
        ["Total Output Tokens", f"{summary['total_output_tokens']:,}"],
        ["Average Input Tokens/Call", f"{summary['avg_input_tokens']:.1f}"],
        ["Average Output Tokens/Call", f"{summary['avg_output_tokens']:.1f}"],
        ["Average Cost/Call", format_currency(summary["avg_cost_per_call"])]
    ]

    output.append(tabulate(overall_data, headers=["Metric", "Value"], tablefmt="grid"))

    # Cost by Node
    output.append("\n" + "-"*60)
    output.append("COST BY NODE")
    output.append("-"*60 + "\n")

    node_data = []
    for node_id, stats in sorted(summary["cost_by_node"].items()):
        node_data.append([
            node_id,
            stats["calls"],
            format_currency(stats["total_cost"]),
            format_currency(stats["avg_cost"]),
            f"{stats['total_tokens']:,}"
        ])

    output.append(tabulate(
        node_data,
        headers=["Node ID", "Calls", "Total Cost", "Avg Cost", "Total Tokens"],
        tablefmt="grid"
    ))

    # Cost by Model
    output.append("\n" + "-"*60)
    output.append("COST BY MODEL")
    output.append("-"*60 + "\n")

    model_data = []
    for model_name, stats in sorted(summary["cost_by_model"].items()):
        model_data.append([
            model_name,
            stats["calls"],
            format_currency(stats["total_cost"]),
            format_currency(stats["avg_cost"]),
            f"{stats['total_tokens']:,}",
            stats["provider"]
        ])

    output.append(tabulate(
        model_data,
        headers=["Model", "Calls", "Total Cost", "Avg Cost", "Total Tokens", "Provider"],
        tablefmt="grid"
    ))

    # Cost by Provider
    output.append("\n" + "-"*60)
    output.append("COST BY PROVIDER")
    output.append("-"*60 + "\n")

    provider_data = []
    for provider, stats in sorted(summary["cost_by_provider"].items()):
        provider_data.append([
            provider,
            stats["calls"],
            format_currency(stats["total_cost"]),
            f"{stats['percentage']:.1f}%"
        ])

    output.append(tabulate(
        provider_data,
        headers=["Provider", "Calls", "Total Cost", "% of Total"],
        tablefmt="grid"
    ))

    output.append("\n" + "="*60 + "\n")

    return "\n".join(output)


def generate_json_report(summary: Dict[str, Any], output_file: str) -> None:
    """
    Generate a JSON report file from summary data.

    Args:
        summary: Dictionary containing summary statistics
        output_file: Path to output JSON file
    """
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)


def format_summary_for_json(summary: Dict[str, Any]) -> Dict[str, Any]:
    """
    Format summary data for JSON serialization (convert to standard types).

    Args:
        summary: Raw summary dictionary

    Returns:
        JSON-serializable dictionary with properly rounded float values
    """
    def round_float(value: float, decimals: int = 6) -> float:
        """Round float to specified decimal places."""
        return round(float(value), decimals)

    # Create a deep copy to avoid modifying original
    import copy
    json_summary = copy.deepcopy(summary)

    # Round all monetary values to 6 decimal places
    for key in ["total_cost", "avg_cost_per_call"]:
        if key in json_summary:
            json_summary[key] = round_float(json_summary[key], 6)

    # Round token averages to 2 decimal places
    for key in ["avg_input_tokens", "avg_output_tokens"]:
        if key in json_summary:
            json_summary[key] = round_float(json_summary[key], 2)

    # Ensure integer values are proper ints
    for key in ["total_calls", "total_input_tokens", "total_output_tokens"]:
        if key in json_summary:
            json_summary[key] = int(json_summary[key])

    # Round nested statistics
    for node_id, stats in json_summary.get("cost_by_node", {}).items():
        stats["total_cost"] = round_float(stats["total_cost"], 6)
        stats["avg_cost"] = round_float(stats["avg_cost"], 6)

    for model_name, stats in json_summary.get("cost_by_model", {}).items():
        stats["total_cost"] = round_float(stats["total_cost"], 6)
        stats["avg_cost"] = round_float(stats["avg_cost"], 6)

    for provider, stats in json_summary.get("cost_by_provider", {}).items():
        stats["total_cost"] = round_float(stats["total_cost"], 6)
        stats["percentage"] = round_float(stats["percentage"], 2)

    return json_summary
