#!/usr/bin/env python3
"""
Cost Reporter CLI Tool
Analyzes workflow session logs and generates cost reports.
"""

import json
import sys
import argparse
from pathlib import Path
from typing import List, Dict, Any
from collections import defaultdict

from report_formatter import (
    format_console_table,
    generate_json_report,
    format_summary_for_json
)


def load_session_logs(file_path: str) -> List[Dict[str, Any]]:
    """
    Load session logs from a JSON file.

    Args:
        file_path: Path to JSON file containing session logs

    Returns:
        List of session log entries

    Raises:
        FileNotFoundError: If the file doesn't exist
        json.JSONDecodeError: If the file is not valid JSON
    """
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    if not isinstance(data, list):
        raise ValueError("JSON file must contain a list of session logs")

    return data


def calculate_summary(logs: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Calculate summary statistics from session logs.

    Args:
        logs: List of session log entries

    Returns:
        Dictionary containing summary statistics including:
        - total_cost: Total cost across all calls
        - total_calls: Number of API calls
        - total_input_tokens: Total input tokens
        - total_output_tokens: Total output tokens
        - avg_input_tokens: Average input tokens per call
        - avg_output_tokens: Average output tokens per call
        - avg_cost_per_call: Average cost per call
        - cost_by_node: Cost breakdown by node_id
        - cost_by_model: Cost breakdown by model_name
        - cost_by_provider: Cost breakdown by provider
    """
    if not logs:
        raise ValueError("No logs provided for analysis")

    # Initialize accumulators
    total_cost = 0.0
    total_input_tokens = 0
    total_output_tokens = 0
    total_calls = len(logs)

    cost_by_node = defaultdict(lambda: {
        "total_cost": 0.0,
        "calls": 0,
        "total_tokens": 0
    })

    cost_by_model = defaultdict(lambda: {
        "total_cost": 0.0,
        "calls": 0,
        "total_tokens": 0,
        "provider": ""
    })

    cost_by_provider = defaultdict(lambda: {
        "total_cost": 0.0,
        "calls": 0
    })

    # Process each log entry
    for log in logs:
        cost = log.get("total_cost_usd", 0.0)
        input_tokens = log.get("input_tokens", 0)
        output_tokens = log.get("output_tokens", 0)
        total_tokens = input_tokens + output_tokens

        node_id = log.get("node_id", "unknown")
        model_name = log.get("model_name", "unknown")
        provider = log.get("provider", "unknown")

        # Update totals
        total_cost += cost
        total_input_tokens += input_tokens
        total_output_tokens += output_tokens

        # Update node statistics
        cost_by_node[node_id]["total_cost"] += cost
        cost_by_node[node_id]["calls"] += 1
        cost_by_node[node_id]["total_tokens"] += total_tokens

        # Update model statistics
        cost_by_model[model_name]["total_cost"] += cost
        cost_by_model[model_name]["calls"] += 1
        cost_by_model[model_name]["total_tokens"] += total_tokens
        cost_by_model[model_name]["provider"] = provider

        # Update provider statistics
        cost_by_provider[provider]["total_cost"] += cost
        cost_by_provider[provider]["calls"] += 1

    # Calculate averages
    avg_cost_per_call = total_cost / total_calls if total_calls > 0 else 0.0
    avg_input_tokens = total_input_tokens / total_calls if total_calls > 0 else 0.0
    avg_output_tokens = total_output_tokens / total_calls if total_calls > 0 else 0.0

    # Add average cost to node and model statistics
    for node_stats in cost_by_node.values():
        node_stats["avg_cost"] = (
            node_stats["total_cost"] / node_stats["calls"]
            if node_stats["calls"] > 0 else 0.0
        )

    for model_stats in cost_by_model.values():
        model_stats["avg_cost"] = (
            model_stats["total_cost"] / model_stats["calls"]
            if model_stats["calls"] > 0 else 0.0
        )

    # Calculate provider percentages
    for provider_stats in cost_by_provider.values():
        provider_stats["percentage"] = (
            (provider_stats["total_cost"] / total_cost * 100)
            if total_cost > 0 else 0.0
        )

    # Build summary dictionary
    summary = {
        "total_cost": total_cost,
        "total_calls": total_calls,
        "total_input_tokens": total_input_tokens,
        "total_output_tokens": total_output_tokens,
        "avg_input_tokens": avg_input_tokens,
        "avg_output_tokens": avg_output_tokens,
        "avg_cost_per_call": avg_cost_per_call,
        "cost_by_node": dict(cost_by_node),
        "cost_by_model": dict(cost_by_model),
        "cost_by_provider": dict(cost_by_provider)
    }

    return summary


def main():
    """
    Main entry point for the cost reporter CLI.
    """
    parser = argparse.ArgumentParser(
        description="Cost Reporter - Analyze workflow session logs and generate cost reports",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s sample_data.json
  %(prog)s logs.json -o report.json
  %(prog)s logs.json --quiet
        """
    )

    parser.add_argument(
        "input_file",
        help="Path to JSON file containing session logs"
    )

    parser.add_argument(
        "-o", "--output",
        default="cost_report.json",
        help="Output JSON report file (default: cost_report.json)"
    )

    parser.add_argument(
        "-q", "--quiet",
        action="store_true",
        help="Suppress console output, only generate JSON report"
    )

    args = parser.parse_args()

    try:
        # Load session logs
        if not args.quiet:
            print(f"Loading session logs from: {args.input_file}")

        logs = load_session_logs(args.input_file)

        if not args.quiet:
            print(f"Loaded {len(logs)} session log entries")

        # Calculate summary
        summary = calculate_summary(logs)

        # Display console table
        if not args.quiet:
            console_output = format_console_table(summary)
            print(console_output)

        # Generate JSON report
        json_summary = format_summary_for_json(summary)
        generate_json_report(json_summary, args.output)

        if not args.quiet:
            print(f"JSON report saved to: {args.output}")

        return 0

    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON format in {args.input_file}: {e}", file=sys.stderr)
        return 1

    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
