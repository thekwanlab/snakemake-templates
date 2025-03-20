import sys
import argparse
import re
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.offsetbox import AnchoredText
import seaborn as sns

def main():
    parser = argparse.ArgumentParser(description='Histogram for a file containing a list of numbers.')
    parser.add_argument('--length-cutoff', '-c', type=int, default=600)
    parser.add_argument('--output-file', '-o', type=argparse.FileType('w'))
    parser.add_argument('filenames', type=open, nargs='+')
    args = parser.parse_args()
    make_histograms(args.output_file, args.filenames, args.length_cutoff)

def make_histograms(output_figure_file, input_files, length_cutoff):
    """Plot histograms of the fragments lengths

    Args:
        output_figure_file (str): path to desired output image file. Should contain a valid image extension ie. `fragment_histograms.png`
        input_files (list[str]): path to files containing list of fragments lengths, one file per sample
        length_cutoff (int): fragments longer than this will not be plotted
    """    
    num_files = len(input_files)
    num_rows, num_cols = get_grid_size(num_files)
    fig_width, fig_height = get_fig_size(num_rows, num_cols)

    fig, axes = plt.subplots(num_rows, num_cols, figsize=(fig_width, fig_height))
    fig.suptitle('Fragment Length Distribution')

    for idx, open_file in enumerate(input_files):
        # read list of fragment lengths
        sample_name = re.search('^.*S\d+', open_file.name).group()
        frag_lengths = np.loadtxt(open_file).astype('int')

        # filter out and count abnormally long fragments
        reasonable_fragment_length_cutoff = length_cutoff
        reasonable_frag_lengths = frag_lengths[frag_lengths < reasonable_fragment_length_cutoff]
        num_unreasonable = frag_lengths.shape[0] - reasonable_frag_lengths.shape[0]
        percent_unreasonable = 1 - reasonable_frag_lengths.shape[0] / frag_lengths.shape[0]

        # what subplot are we plotting on
        if num_files == 1:
            ax = axes
        elif num_cols == 1:
            ax = axes[idx]
        else:
            ax = axes[idx // num_rows][idx % num_rows]

        ax.hist(
            reasonable_frag_lengths, 
            log=False, bins=50,
            color='steelblue', alpha=0.9
        )
        ax.set_title(sample_name)
        ax.set_xlabel('Fragment length (bp)')
        ax.ticklabel_format(axis='x', style='plain')

        at = AnchoredText(
            f"""
            Fragments over {reasonable_fragment_length_cutoff}bp
            {num_unreasonable}
            {percent_unreasonable:2.4%}
            """,
            loc = 'right', pad = 0.2, borderpad = 2,
            frameon = False
        )
        ax.add_artist(at)
    
    sns.despine(fig, left=True, bottom=True)
    plt.xticks(rotation = 30)
    fig.savefig(output_figure_file.name, bbox_inches='tight')

def get_grid_size(num_files):
    """How many rows and columns should the grid of histograms have

    Args:
        num_files (int): number of samples

    Returns:
        tuple[int, int]: num rows, num columns
    """    
    if num_files == 1:
        return num_files, 1
    else:
        return (num_files + 1) // 2, 2

def get_fig_size(num_rows, num_cols):
    """Define figure size in inches

    Args:
        num_rows (int): 
        num_cols (int): 

    Returns:
        tupe[int, int]: 
    """    
    return 8*num_cols, 5*num_rows

if __name__ == '__main__':
    main()
