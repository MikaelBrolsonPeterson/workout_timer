#!/usr/bin/env python3
from argparse import ArgumentParser
from typing import Sequence, Optional, NamedTuple
from sys import stderr
from signal import signal, SIGTERM
from art import text2art
import numpy as np
import time
import os

exercises = {"Jumping jacks": 30,
             "Jägarställning": 30,
             "Armhävningar": 30,
             "Sit-ups": 30,
             "Step-up på stol": 30,
             "Knäböj": 30,
             "Triceps dip": 30,
             "Planka": 30,
             "Höga knän": 30,
             "Utfall": 30,
             "Armhävning med rotation": 30,
             "Sidplanka": 30, } 

class Args(NamedTuple):
    exercise: str
    repetitions: int

class SaySomethingError(Exception):
    pass


def parse_args(argv: Optional[Sequence[str]] = None) -> Args:
    parser = ArgumentParser()
    parser.add_argument("-e", "--exercise", default="7_minute")
    parser.add_argument("-r", "--repetitions", type = int, default=1)


    return Args(**parser.parse_args(argv).__dict__)


def sigterm_handler(_, __):
    raise SystemExit(1)


def main(argv: Optional[Sequence[str]] = None):
    args = parse_args(argv)

    if args.exercise == "ni":
        raise SaySomethingError('Saying "ni" is forbidden')

    for rep in np.arange(0,args.repetitions):
        print(text2art(f"Rep {rep+1}", font='block'))
        for name, duration in exercises.items():
            print(text2art(name))
            # The argument to the function may be any descriptive text
            os.system('pause')
            for i in np.arange(1,duration+1):
                # Generate the ASCII art as a string
                ascii_string = text2art(str(i))

                # Use standard print to control the ending character
                print(ascii_string.rstrip('\n'), end='\r', flush=True)

                time.sleep(1)
    
    print(text2art("Done!"))


if __name__ == "__main__":
    signal(SIGTERM, sigterm_handler)

    try:
        main()
    except KeyboardInterrupt:
        stderr.write("ok, bye\n")
        exit(1)
    except SaySomethingError as e:
        stderr.write(f"Error: {e}")
        exit(1)

