# -*- coding: utf-8 -*-
"""Utility libraries: tqdm, loguru, click"""
import time
from tqdm import tqdm
from loguru import logger
import click

# tqdm progress bar
for i in tqdm(range(10), desc="tqdm progress"):
    time.sleep(0.05)

# loguru logging
logger.info("Loguru info message")

# click command line (simulated)
@click.command()
def cli():
    click.echo("click command")
print("click decorator defined")