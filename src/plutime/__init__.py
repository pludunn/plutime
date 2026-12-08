import click
import time
import datetime
import zoneinfo
import sys


@click.group(help="Plutime is a command-line tool for working with time and dates.")
def main() -> None:
    pass


@main.command(help="Show a live clock in the terminal.")
@click.option("--zonekey", "-z", default="America/New_York", type=str, help="Time zone key to display the clock in. Default is 'America/New_York'.")
@click.option("--format", "-f", default="%Y/%m/%d %H:%M:%S.%f %Z (GMT%z)", type=str, help="Format string for displaying the time. Default is '%Y/%m/%d %H:%M:%S.%f %Z (GMT%z)'.")
@click.option("--refresh-rate", "-r", default=50, type=int, help="Refresh rate in milliseconds for updating the clock display. Default is 50 ms.")
def clock(zonekey: str, format: str, refresh_rate: int) -> None:
    try:
        tz = zoneinfo.ZoneInfo(zonekey)
    except Exception as e:
        click.echo(f"Error: Invalid time zone key '{zonekey}'. Please provide a valid time zone key.")
        return
    reset = "\033[1A\033[2K" * format.count("\n") + "\r\033[0m"
    sys.stdout.write("\033[0m")
    sys.stdout.write(datetime.datetime.now(tz).strftime(format))
    sys.stdout.flush()
    while True:
        time.sleep(refresh_rate / 1000)
        sys.stdout.write(reset)
        sys.stdout.write(datetime.datetime.now(tz).strftime(format))
        sys.stdout.flush()


if __name__ == "__main__":
    main()
