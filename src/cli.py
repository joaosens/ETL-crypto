import argparse as arg
from pipeline import main
def cli():
    pars = arg.ArgumentParser()
    pars.add_argument("--config", required=True)
    args = pars.parse_args()
    main(args.config)
if __name__ == "__main__":
    cli()


