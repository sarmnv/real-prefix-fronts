"""Plot a previously saved front JSON record."""
import argparse

from prefix_fronts import plot_front, read_front

parser = argparse.ArgumentParser()
parser.add_argument("record")
parser.add_argument("--output", default="front.png")
args = parser.parse_args()

plot_front(read_front(args.record), path=args.output)
