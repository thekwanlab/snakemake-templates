# snakemake-templates


This repository contains modular rules and pathways for our Snakemake pipelines.

## Usage

1. Navigate to you project directory
2. List the available pipelines with `mksnake`
3. Clone the appropriate pipeline template to your project directory with `mksnake <template>`
4. The template is functional in its basic state by running `snakemake --profile default` (the default profile is installed by `kwanlab_update`). However it can be customized.
	1. Portions of the pipeline can be eliminated by removing some desired output files. Do this by commenting out lines in the `all` rule.
	2. Individual rules can be customized (rewritten). ~~Exclude said rules from the `import` statement by added `exclude <rulename>` to the end of that line. Then rewrite the rule at the bottom of the file.~~
		1. See thekwanlab/helpers#19 for why this doesn't work and alternative solutions
