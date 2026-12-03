# Install scikit-image and napari with Conda

## Installation

### Install a conda package manager
We recommend the usage of [miniforge](https://conda-forge.org/download/) for licensing reasons. GUI based packege manage (like Anaconda) may not allow to install specific version as required here.
 1. **OSX and linux**:  Start the termina. If in the terminal you do not see `(base)` left of the shell prompt you need to activate conda. Assuming you installed on your home directory under `miniforge3`

	```
	source ~/miniforge3/bin/activate
	```

 2. **Windows**: Search `Miniforge3` in the command prompt and start the standard command tool (not the powershell, as this often does not works properly).

### Install the course environment

Within a terminal window execute:

```
python -c "from urllib.request import urlretrieve; urlretrieve('https://raw.githubusercontent.com/NEUBIAS/training-resources/tool_installation_arif/skimage_napari_env.yaml', 'skimage_napari_env.yaml')"

```

This will locally download the environment file that would be used to create a conda environment.


Now copy and paste the following in the terminal window:
```
conda env create --file skimage_napari_env.yaml
```

This will create an environment named `skimage-napari-tutorial` with the necessary packages for the course.

If you already have a working `skimage-napari-tutorial` environment for this course, skip creation and activate it below. After testing it, use the [OME-Zarr hands-on activity](napari_ome_zarr_activity.md) to try a plugin in a clone.

## Use the course environment

### Activate the environment and open a notebook

1. Create a directory called `skimage-napari-tutorial` (e.g. on your Desktop)
1. Open a terminal window (see above)
1. Go into the above directory `cd skimage-napari-tutorial`
1. `conda activate skimage-napari-tutorial`
1. `jupyter notebook` or `jupyter lab`

### Test the environment

Activate the environment and open a notebook (see above).

1. Download [test_installation_skimage_napari.py](https://neubias.github.io/training-resources/functions/test_installation_skimage_napari.py) to
the `skimage-napari-tutorial` directory.
1. Richt-click on `test_installation_skimage_napari.py` and choose _Open with -> Notebook_. You will get a notebook with preconfigured cells. Run the cells one by one (`Run` button or `Shift-Enter`). The napari GUI will show twice the same image.
1. Create a new notebook
	- `New  > Python 3`
    - type following commands in a cell and execute the cell by pressing the `Run` button or `Shift-Enter`.


``` python
# %% [markdown]
# # Test python napari skimage install

# %%
# Instantiate the napari viewer
import napari
viewer = napari.Viewer()

# %%
# Read the intensity image
from skimage.io import imread
fpath = 'https://github.com/NEUBIAS/training-resources/raw/master/image_data/xy_8bit__two_cells.tif'
image = imread(fpath)

# %%
# View the intensity image
viewer.add_image(image)

# %%
# Read via bioio library
from bioio import BioImage
img = BioImage(fpath)
img_data = img.get_image_data()
# View the intensity image
viewer.add_image(img_data)
```

## Run code in the environment

Activate the environment (see above).

To run code either:
 * (with package `jupytext`) create an empty file, e.g. `my_code.py` in the `skimage-napari-tutorial` directory.
	Copy the activity code to this file and save the file. From the `jupyter` main landing page right-click on the file and choose _Open with -> Notebook_.
 *  Create a new notebook `New > Python 3` and copy the code in the activity into the notebook.

<!--
## Troubleshooting (deprecated)

### Ubuntu: Napari fails to show 3D viewer

We've encountered an OpenGL error for the napari 3D viewer on a Ubuntu machine when using the conda environment installed as described above.

This installation procedure got it to work (Note: not yet tested for all modules):

```
conda create -n skimage-napari-tutorial --override-channels -c conda-forge python=3.9
conda activate skimage-napari-tutorial
pip install napari[all]
pip install notebook
pip install jupytext
conda install --override-channels -c conda-forge -c euro-bioimaging -c nodefaults openijtiff
``` -->
