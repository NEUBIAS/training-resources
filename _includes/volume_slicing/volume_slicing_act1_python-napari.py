# %%
# Download this image:
# https://github.com/NEUBIAS/training-resources/raw/master/image_data/xyz_16bit_calibrated__dna_metaphase.tif

# Start napari viewer
import napari
viewer = napari.Viewer()

# %%
# Access the 3D array in the image layer
image = viewer.layers['xyz_16bit_calibrated__dna_metaphase'].data
shape = image.shape
print("Image shape:", shape)

# %%
# Compare the non-scaled image to the scaled image. You can also use the 3D view to better appreciate the dimensions.
voxel_dims = (0.300, 0.1377745, 0.1377745) # original voxel dimensions in µm, in order ZYX
viewer.add_image(image, name="Scaled to physical world dimensions", scale=voxel_dims) # Note that the scaled image layer contains the exact same data as the non-scaled image, but is only visualized differently to show the correct proportions.

# %%
# Create 2D slices (YX, ZX, and ZY)
mid_z_slice_ind = int(shape[0] / 2)
mid_y_slice_ind = int(shape[1] / 2)
mid_x_slice_ind = int(shape[2] / 2)

viewer.add_image(image[mid_z_slice_ind], name=f"z={mid_z_slice_ind}")
viewer.add_image(image[mid_z_slice_ind], name=f"scaled: z={mid_z_slice_ind}", scale = voxel_dims[1:])
viewer.add_image(image[:, mid_y_slice_ind, :], name=f"y={mid_y_slice_ind}")
viewer.add_image(image[:, mid_y_slice_ind, :], name=f"scaled: y={mid_y_slice_ind}", scale = [voxel_dims[0], voxel_dims[2]])
viewer.add_image(image[:, :, mid_x_slice_ind], name=f"x={mid_x_slice_ind}")
viewer.add_image(image[:, :, mid_x_slice_ind], name=f"scaled: x={mid_x_slice_ind}", scale = voxel_dims[:2])

# add bounding boxes to each image
for layer in viewer.layers:
    layer.bounding_box.visible=True

# View in grid mode
viewer.canvas.grid.stride = 2
viewer.canvas.grid.shape = (1, -1)
viewer.canvas.grid.enabled=True