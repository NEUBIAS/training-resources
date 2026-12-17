---
title: Automatic thresholding
layout: module
prerequisites:
  - "[Thresholding](../binarization)"
objectives:
  - "Understand how an image histogram can be used to derive a threshold"
  - "Apply automatic threshold to distinguish foreground and background pixels"
  - "Compare the results of different automatic thresholding methods"
  - "Understand the difference between stack-wide and slice-wise thresholding of 3D images"

motivation: |
  Manually determining a threshold value can be tedious and subjective, potentially introducing bias and reducing the reproducibility of segmentation results. Manual thresholding also becomes impractical when analysing large image datasets. Automatic thresholding methods use mathematical criteria to determine threshold values from image data. These methods can improve reproducibility and facilitate the processing of large datasets. However, the suitability of a thresholding method depends on the characteristics of the image and the objects of interest.

concept_map: >
  graph TD
    I("Input image") --> H("Image histogram")
    H -- Automatic thresholding algorithm --> T("Threshold value")
    I --> A("Apply threshold")
    T --> A
    A --> B("Binary image")

figure: /figures/auto_threshold.png
figure_legend: Comparison of the Huang and Otsu automatic thresholding methods. Input images, intensity histograms showing the Huang (blue) and Otsu (orange) thresholds, and the corresponding binary images.

multiactivities:
  - ["auto_threshold/auto_threshold_act1.md", [["ImageJ GUI", "auto_threshold/auto_threshold_act1_imagejgui.md", "markdown"], ["skimage napari", "auto_threshold/auto_threshold_act1_skimage_napari.py", "python"],["Galaxy", "auto_threshold/auto_threshold_act1_galaxy.md"]]]
  - ["auto_threshold/auto_threshold_act2.md", [["ImageJ GUI", "auto_threshold/auto_threshold_act2_imagejgui.md", "markdown"], ["skimage napari", "auto_threshold/auto_threshold_act2_skimage_napari.py", "python"]]]

assessment: >

  ### True or False
    - A global single-threshold method applied to the histogram of an entire 3D image determines one threshold value for the entire volume.
    - Automatic thresholding always produces better segmentation results than manual thresholding in the presence of noise.
    - Different automatic thresholding methods can determine different threshold values for the same image.
    - Automatically generated binary masks do not require visual inspection.

    > ## Solution
    >   - **True.** The same threshold is applied to all voxels in the volume.
    >   - **False.** Segmentation quality depends on the image characteristics and the thresholding method.
    >   - **True.** Different methods use different mathematical criteria.
    >   - **False.** Automatic thresholding does not guarantee accurate segmentation.
    {: .solution}

learn_next:
  - "[Connected component labeling](../connected_components)"

external_links:
- Overview of [automatic thresholding methods in ImageJ](https://imagej.net/plugins/auto-threshold)
- "Further reading: [Introduction to Bioimage Analysis by Pete Bankhead - Thresholding](https://bioimagebook.github.io/chapters/2-processing/3-thresholding/thresholding.html)"

---

### Key points
- Most auto thresholding methods do two class clustering
- If the histogram is bimodal, most automated methods will perform well
- If the histogram has more than two peaks, automated methods could produce noisy results
- Automatic methods choose thresholds according to different criteria. Their usefulness depends on the image and the objects you want to detect. Always inspect the resulting mask over the original image.
