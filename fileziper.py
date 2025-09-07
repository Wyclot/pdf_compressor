import argparse
import os.path
import shutil
import subprocess
import sys


""" 
Simple python wrapper script to use ghoscript function to compress PDF files.

Compression levels:
    0: default - almost identical to /screen, 72 dpi images
    1: prepress - high quality, color preserving, 300 dpi imgs
    2: printer - high quality, 300 dpi images
    3: ebook - low quality, 150 dpi images
    4: screen - screen-view-only quality, 72 dpi images

Dependency: Ghostscript.
On MacOSX install via command line `brew install ghostscript`. 
"""

def compress(input_file:str,output_file:str,power:int=0):
    quality = {
        0: '/default',
        1: '/prepress',
        2: '/printer',
        3: '/ebook',
        4: '/screen',
    }

    if not os.path.isfile(input_file):
        print('Input is invalid{}'.format(input_file))
        sys.exit(1)
    if power <0 or power> len(quality)-1:
        print('Input is invalid{}'.format(power))
        sys.exit(1)


    if input_file.split('.')[-1].lower()!='pdf':
        print('Input is invalid{} and it should be pdf'.format(input_file))
        sys.exit(1)
    gs=ghost_script_path()
    print('Compressing {}...'.format(input_file))

    initail_size=os.path.getsize(input_file)
    print("The initial size", initail_size)
    subprocess.call(
        [
            gs,
            "-sDEVICE=pdfwrite",
            "-dCompatibilityLevel=1.7",
            "-dPDFSETTINGS={}".format(quality[power]),
            "-dEmbedAllFonts=true",
            "-dSubsetFonts=true",
            "-dNOPAUSE",
            "-dQUIET",
            "-dBATCH",
            "-sOutputFile={}".format(output_file),
            input_file,
        ]
    )
    final_size=os.path.getsize(output_file)
    compressed_size=1-(final_size/initail_size)
    print('Compressed by {0:.0%}'.format(compressed_size))
    print("Final file size is {0:.5f}MB".format(final_size / 1000000))
    print("Done.")

def ghost_script_path():
    return r"C:\Program Files\gs\gs10.05.1\bin\gswin64c.exe"



def main():
    parser=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('input',help="Input PDF file")
    parser.add_argument('output', nargs='?', default=None, help="Output PDF file (optional)")
    parser.add_argument('-c', '--compress', type=int, default=2, help="Compression level 0-4")
    parser.add_argument('-b', '--backup', action='store_true', help="Backup the original file")

    args = parser.parse_args()

    if args.compress is None:
        args.compress = 2

    if args.output is None:
        args.output = 'temp.pdf'

    compress(args.input,args.output,args.compress)


    if args.output=='temp.pdf':
        if args.backup:
            shutil.copyfile(args.input, args.input.replace(".pdf", "_BACKUP.pdf"))
        shutil.copyfile(args.output, args.input)
        os.remove(args.output)

if __name__ == "__main__":
    main()



