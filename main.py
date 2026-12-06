"""Write the December 6 illustrated edition in the contest sandbox."""
import os
from pathlib import Path


def publish(directory):
    directory.mkdir(parents=True, exist_ok=True)
    source = Path(__file__).with_name('edition.png')
    (directory / 'entry.png').write_bytes(source.read_bytes())


if __name__ == '__main__':
    publish(Path(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')))
