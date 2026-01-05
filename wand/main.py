import click
import trio
from wand.core.FlowLoader import FlowLoader
from wand.components import COMPONENT_REGISTRY
from wand.cli.wallet import wallet
from wand.cli.binary import bin


@click.group()
def cli():
    """Wand: FBP framework and CLI tool."""
    from wand.core.proxy import enforce_tor_env
    enforce_tor_env()

cli.add_command(wallet)
cli.add_command(bin)


@cli.command()
@click.argument("yaml_file", type=click.Path(exists=True))
def run(yaml_file):
    """Run an FBP app from a YAML file."""
    with open(yaml_file, "r") as f:
        yaml_content = f.read()
    
    loader = FlowLoader(COMPONENT_REGISTRY)
    app = loader.load_from_yaml(yaml_content)
    
    click.echo(f"Running Flow App: {app.component_id}")
    trio.run(app.run)

if __name__ == "__main__":
    cli()
