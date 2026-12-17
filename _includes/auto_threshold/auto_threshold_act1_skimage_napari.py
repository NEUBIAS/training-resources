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
# Inspect image data type, shape and intensity range
print(f'Image 1: Data type = {img1.dtype}, Shape = {img1.shape}, Min = {img1.min()}, Max = {img1.max()}')
print(f'Image 2: Data type = {img2.dtype}, Shape = {img2.shape}, Min = {img2.min()}, Max = {img2.max()}')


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
bins = np.arange(257) - 0.5
plt.hist(img1.flatten(), bins=bins, log=True, histtype="step", label="image1");
plt.hist(img2.flatten(), bins=bins, log=True, histtype="step", label="image2");
plt.xlabel("Pixel intensity")
plt.ylabel("Pixel count (log scale)")
plt.legend()
plt.show()

# %%
# Try the same manual threshold for both images
thr1 = 25
thr2 = 25

manual_thresholded1 = img1>thr1
manual_thresholded2 = img2>thr2

viewer.add_labels(manual_thresholded1, name='manual_thresholded1', opacity = 0.4)
viewer.add_labels(manual_thresholded2, name='manual_thresholded2', opacity = 0.4, visible=False)
viewer.layers['manual_thresholded2'].new_colormap() # to get a new (different) colormap
# Inspect each mask with its corresponding image layer.
# Identify possible problems with this solution.

# %%
# Adjust the manual threshold for image 2 and inspect the result again
thr2 = 75
manual_thresholded2 = img2>thr2
viewer.layers['manual_thresholded2'].data = manual_thresholded2

# %% [markdown]
# Explore auto-thresholding options on:
# https://scikit-image.org/docs/stable/api/skimage.filters.html

# %%
# Obtain the threshold values using the mean method
from skimage.filters import threshold_mean

thr1 = threshold_mean(img1)
print(f'Threshold for image 1 = {thr1}\n')
mean_thresholded1 = img1>thr1

thr2 = threshold_mean(img2)
print(f'Threshold for image 2 = {thr2}\n')
mean_thresholded2 = img2>thr2

# %%
# Visualise automatically thresholded images
viewer.layers['manual_thresholded1'].visible = False
viewer.layers['manual_thresholded2'].visible = False
viewer.add_labels(mean_thresholded1, name='mean_thresholded1', opacity = 0.4)
viewer.add_labels(mean_thresholded2, name='mean_thresholded2', opacity = 0.4, visible=False)

# To get a new (different) colormap
viewer.layers['mean_thresholded1'].new_colormap()
viewer.layers['mean_thresholded2'].new_colormap()

# %%
# Obtain threshold values using Otsu's method
from skimage.filters import threshold_otsu

thr1 = threshold_otsu(img1)
print(f'Threshold for image 1 = {thr1}\n')
otsu_thresholded1 = img1>thr1

thr2 = threshold_otsu(img2)
print(f'Threshold for image 2 = {thr2}\n')
otsu_thresholded2 = img2>thr2

# %%
# Visualise the Otsu masks
viewer.layers['mean_thresholded1'].visible = False
viewer.layers['mean_thresholded2'].visible = False
viewer.add_labels(otsu_thresholded1, name='otsu_thresholded1', opacity = 0.4)
viewer.add_labels(otsu_thresholded2, name='otsu_thresholded2', opacity = 0.4, visible=False)
# Inspect one image and its corresponding mask at a time.

# %%
# Explore other thresholding options
# Multi-Otsu thresholding determines multiple thresholds to separate
# image intensities into more than two classes.

# %%
# Close the viewer (CI test requires this)
viewer.close()
plt.close('all')
