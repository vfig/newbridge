# Package the mission! Run this from cmd.exe: 'python package.py [-kpf] <zipfile>'
import sys
ARGV = sys.argv[1:]

def is_kpf_mode():
    if len(ARGV) < 2:
        return False
    return (ARGV[0] == '-kpf')

# These files and directories will be included.
#
INCLUDE = [
    # Subdirs
    'books',
    'fam',
    'intrface',
    'mesh',
    # 'movies', # movies are handled through the RENAME now
    'obj',
    'snd',
    'sq_scripts',
    'strings',
    'subtitles',

    # Files
    'fm.cfg',
    'newbridge.gam',
    'miss20.mis',
    'miss20.mis.dml',
    'readme.txt',
    'readme_contest.txt',
    ]

# To exclude specific files from subdirs, put them here
#
EXCLUDE = [
    'sq_scripts\\testamb.nut',
    ]

if is_kpf_mode():
    INCLUDE += [
        'menu',
        'campaigninfo.json',
        'campaignimage.png',
        ]

    RENAME = {
        'movies\\b20.webm': 'movies\\b20.avi',
        'movies\\cs20.webm': 'movies\\cs20.avi',
        'movies\\credits.webm': 'movies\\credits.avi',
        }
else:
    RENAME = {
        'movies\\b20.mp4': 'movies\\b20.avi',
        'movies\\cs20.mp4': 'movies\\cs20.avi',
        'movies\\credits.mp4': 'movies\\credits.avi',
        }

def get_zipfile_arg():
    if len(ARGV) < 1:
        raise ValueError("Missing zipfile argument!")
    if len(ARGV) > 2:
        raise ValueError("Too many arguments!")
    return ARGV[-1]

def get_zipfile_name():
    name = get_zipfile_arg()
    lname = name.lower()
    if is_kpf_mode():
        if lname.endswith('.zip'):
            raise ValueError("zipfile must not have .zip extension when -kpf used!")
        elif not lname.endswith('.kpf'):
            name += '.kpf'
    else:
        if lname.endswith('.kpf'):
            raise ValueError("zipfile must not have .kpf extension unless -kpf used!")
        elif not name.lower().endswith('.zip'):
            name += '.zip'
    return name

def gather_files():
    from os import scandir
    from os.path import isdir
    def listdir_recursive(*paths):
        paths = set(paths)
        dirs = set(p for p in paths if isdir(p))
        files = paths - dirs
        while dirs:
            d = dirs.pop()
            for f in scandir(d):
                if f.is_dir():
                    dirs.add(f.path)
                else:
                    files.add(f.path)
        return files
    included_files = listdir_recursive(*INCLUDE)
    excluded_files = listdir_recursive(*EXCLUDE)
    rename_files = set(RENAME.keys())
    return sorted((included_files - excluded_files) | rename_files)

def create_package(files, package_name):
    from os import replace
    from zipfile import ZipFile, ZIP_DEFLATED, ZIP_STORED
    compression = (ZIP_STORED if is_kpf_mode() else ZIP_DEFLATED)
    TEMP_PACKAGE = '.package.zip'
    with ZipFile(TEMP_PACKAGE, mode='w', compression=compression) as zf:
        for f in files:
            destf = RENAME.get(f, f)
            print("> " + f)
            zf.write(f, destf)
    replace(TEMP_PACKAGE, package_name)
    print(package_name + " created.")

if __name__ == '__main__':
    create_package(gather_files(), get_zipfile_name())
