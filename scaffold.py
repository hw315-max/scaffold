#!/usr/bin/env python3
"""Create a small, git-initialized project skeleton."""

import argparse
import os
from pathlib import Path
import subprocess
import textwrap


TEMPLATE_PATH = Path(__file__).with_name(".gitignore_template")


def build_parser() -> argparse.ArgumentParser:
    """Build and return the command-line argument parser."""
    parser = argparse.ArgumentParser(
        description="Create a project skeleton and initialise its Git repository."
    )
    parser.add_argument("name", help="Name of the project to create")
    parser.add_argument(
        "-d",
        "--dir",
        default=Path.cwd(),
        type=Path,
        help="Parent directory for the project (default: current directory)",
    )
    parser.add_argument(
        "-p",
        "--platform",
        choices=("python", "node", "generic"),
        default="python",
        help="Project type (default: python)",
    )
    parser.add_argument(
        "-g",
        "--github",
        action="store_true",
        help="Create and push a public GitHub repository using gh",
    )
    parser.add_argument(
        "--desc",
        help="Project description (default: generated from the project name)",
    )
    return parser


def make_readme(name: str, description: str) -> str:
    """Return README content for a newly created project."""
    return textwrap.dedent(
        f"""\
        # {name}

        {description}

        ## Quick Start

        Add setup and run instructions for this project here.

        ## License

        MIT
        """
    )


def create_project(project_dir: Path, name: str, platform: str, description: str) -> list[Path]:
    """Create the project files and return their paths relative to the project."""
    try:
        project_dir.mkdir()
    except OSError as error:
        raise RuntimeError(f"Could not create project directory: {error}") from error

    try:
        gitignore = TEMPLATE_PATH.read_text(encoding="utf-8")
    except OSError as error:
        raise RuntimeError(f"Could not read .gitignore template: {error}") from error

    files = [Path("README.md"), Path(".gitignore")]
    try:
        (project_dir / "README.md").write_text(make_readme(name, description), encoding="utf-8")
        (project_dir / ".gitignore").write_text(gitignore, encoding="utf-8")

        if platform == "python":
            (project_dir / "requirements.txt").write_text("", encoding="utf-8")
            files.append(Path("requirements.txt"))
        elif platform == "node":
            package_json = textwrap.dedent(
                f"""\
                {{
                  \"name\": \"{name}\"
                }}
                """
            )
            (project_dir / "package.json").write_text(package_json, encoding="utf-8")
            files.append(Path("package.json"))
    except OSError as error:
        raise RuntimeError(f"Could not create project files: {error}") from error

    return files


def run_command(command: list[str], project_dir: Path) -> None:
    """Run a setup command in the project directory with useful missing-tool errors."""
    try:
        subprocess.run(command, cwd=project_dir, check=True)
    except FileNotFoundError as error:
        raise RuntimeError(f"Required command not found: {command[0]}") from error
    except subprocess.CalledProcessError as error:
        raise RuntimeError(f"Command failed ({error.returncode}): {' '.join(command)}") from error


def main() -> int:
    """Parse arguments, create the project, and initialise version control."""
    args = build_parser().parse_args()
    parent_dir = args.dir.expanduser().resolve()
    project_dir = parent_dir / args.name
    description = args.desc or f"A project named {args.name}."

    if project_dir.exists():
        print(f"Error: project directory already exists: {project_dir}")
        return 1
    if not parent_dir.is_dir():
        print(f"Error: parent directory does not exist: {parent_dir}")
        return 1

    try:
        files = create_project(project_dir, args.name, args.platform, description)
        run_command(["git", "init"], project_dir)
        run_command(["git", "add", "-A"], project_dir)
        run_command(["git", "commit", "-m", "Initial commit"], project_dir)
        if args.github:
            run_command(["gh", "repo", "create", "--public", "--source", ".", "--push"], project_dir)
    except RuntimeError as error:
        print(f"Error: {error}")
        return 1

    print(f"✓ Created {args.name} in {project_dir}")
    print("Files:")
    for file_path in files:
        print(f"  - {file_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
