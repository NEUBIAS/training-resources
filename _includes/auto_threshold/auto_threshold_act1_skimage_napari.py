# %%
# Apply manual and automated thresholds

# %%
# initial imports
import napari
import numpy as np
from bioio import BioImage

# %%
# Read two images
img_obj1 = BioImage('https://github.com/NEUBIAS/training-resources/raw/master/image_data/xy_8bit__nuclei_without_offset.tif')
img1 = img_obj1.data
img_obj2 = BioImage('https://github.com/NEUBIAS/training-resources/raw/master/image_data/xy_8bit__nuclei_with_offset.tif')
img2 = img_obj2.data

# %%
# Print the order of image dimensions
print(f'Axes order of image 1 = {img_obj1.dims.order}')
print(f'Axes order of image 2 = {img_obj2.dims.order}')

# %%
# Inspect image data type and value range
print(img1.dtype, img1.shape, img1.min(), img1.max())
print(img2.dtype, img2.shape, img2.min(), img2.max())


# %%
# Instantiate the napari viewer and display the images
viewer = napari.Viewer()

# %%
# Add the images
viewer.add_image(img1, name="image1")
viewer.add_image(img2, name="image2")


# Add bounding boxes and colorbars for each channel
viewer.layers[0].bounding_box.visible = True
viewer.layers[0].colorbar.visible = True
viewer.layers[1].bounding_box.visible = True
viewer.layers[1].colorbar.visible = True


# %%
# Show the histogram
import matplotlib.pyplot as plt
plt.hist(img1.flatten(), bins=np.arange(img1.max()+1), log=True);
plt.hist(img2.flatten(), bins=np.arange(img2.max()+1), log=True);

# %%
# Try manual thresholding
thr1 = 25
thr2 = 75

manual_thresholded1 = img1>thr1
manual_thresholded2 = img2>thr2

viewer.add_labels(manual_thresholded1, name='manual_thresholded1', opacity = 0.4)
viewer.add_labels(manual_thresholded2, name='manual_thresholded2', opacity = 0.4)
viewer.layers['manual_thresholded2'].new_colormap() # to get a new (different) colormap
# Identify possible problems with this solution

# %% [markdown]
# Explore auto-thresholding options on:
# https://scikit-image.org/docs/stable/api/skimage.filters.html

# %%
# Obtain the thresholding values
from skimage.filters import threshold_mean

thr1 = threshold_mean(img1)
print(f'Threshold for image 1 = {thr1}\n')
mean_thresholded1 = img1>thr1

thr2 = threshold_mean(img2)
print(f'Threshold for image 2 = {thr2}\n')
mean_thresholded2 = img2>thr2

# %%
# Visualize auto-thresholded images
viewer.add_labels(mean_thresholded1, name='mean_thresholded1', opacity = 0.4)
viewer.add_labels(mean_thresholded2, name='mean_thresholded2', opacity = 0.4)

# To get a new (different) colormap
viewer.layers['mean_thresholded1'].new_colormap()
viewer.layers['mean_thresholded2'].new_colormap()

# %%
# Explore other thresholding options
# Note that there exists a threshold_multiotsu function to handle cases with multi-peaks histograms

# %%
# Close the viewer (CI test requires this)
viewer.close()
plt.close('all')
