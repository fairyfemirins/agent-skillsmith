import os
import subprocess
import click

def run_tests(path):
    """Run tests for an agent skill."""
    test_dir = os.path.join(path, "tests")
    if not os.path.exists(test_dir):
        raise click.ClickException("tests/ directory not found!")

    result = subprocess.run(["pytest", test_dir], capture_output=True, text=True)
    if result.returncode != 0:
        raise click.ClickException(f"Tests failed: {result.stderr}")

    click.echo("Tests passed!")