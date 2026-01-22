from email.policy import default

import click
import logging
from rich.logging import RichHandler
from .core import OdooUpgrader

# Configure Base Logging with Rich Handler for Console
logging.basicConfig(
    level="INFO",
    format="%(message)s",
    datefmt="[%X]",
    handlers=[RichHandler(rich_tracebacks=True, show_level=False, show_path=False)]
)


@click.command()
@click.option(
    "--source",
    required=True,
    help="Path to local .zip/.dump file or URL"
)
@click.option(
    "--version",
    required=True,
    type=click.Choice(OdooUpgrader.VALID_VERSIONS),
    help="Target Odoo version"
)
@click.option(
    "--extra-addons",
    required=False,
    help="Custom addons location: can be a local folder, a local .zip file, or a URL to a .zip file."
)
@click.option(
    "--verbose",
    is_flag=True,
    help="Enable verbose logging"
)
@click.option(
    "--postgres-version",
    default="15",
    help="PostgreSQL version for the database container (default: 13)"
)
@click.option(
    "--log-file",
    type=click.Path(),
    help="Path to log file"
)
@click.option(
    "--db-host",
    default="localhost",
    help="Database host (default: localhost)"
)
@click.option(
    "--db-port",
    default="5432",
    help="Database port (default: 5432)"
)
@click.option(
    "--db-user",
    default="odoo",
    help="Database user (default: odoo)"
)
@click.option(
    "--db-password",
    default="odoo",
    help="Database password (default: odoo)"
)
@click.option(
    "--db-name",
    default="odoo",
    help="Database name (default: odoo)"
)
def main(source, version, extra_addons, verbose, postgres_version, log_file, db_host, db_port, db_user, db_password, db_name):
    """
    Odoo Database Upgrade Tool.

    Automates the upgrade of an Odoo database (zip or dump)
    to a target version using OCA/OpenUpgrade.
    """
    if log_file:
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(logging.DEBUG if verbose else logging.INFO)
        file_handler.setFormatter(logging.Formatter('%(asctime)s [%(levelname)s] %(message)s'))

        logger = logging.getLogger("odooupgrader")
        logger.addHandler(file_handler)
        logger.setLevel(logging.DEBUG if verbose else logging.INFO)

    upgrader = OdooUpgrader(
        source=source,
        target_version=version,
        extra_addons=extra_addons,
        verbose=verbose,
        postgres_version=postgres_version,
        db_host=db_host,
        db_port=db_port,
        db_user=db_user,
        db_password=db_password,
        db_name=db_name
    )
    upgrader.run()


if __name__ == "__main__":
    main()