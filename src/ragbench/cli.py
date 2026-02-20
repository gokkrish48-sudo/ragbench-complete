
import click

@click.group()
def cli():
    pass

@cli.command()
@click.option('--config', default='configs/default.yaml')
def eval(config):
    print(f"Running offline evaluation using {config}")

@cli.command()
@click.option('--config', default='configs/default.yaml')
def sweep(config):
    print(f"Running fusion sweep using {config}")

if __name__ == '__main__':
    cli()
