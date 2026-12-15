#### Introduction

This implementation uses the **Smart Microscopy Exercise**, a Python notebook in Google Colab. Paired 5× and 20× images show adherent HeLa cells exposed to GFP-labelled *Yersinia pseudotuberculosis*. DIC shows cell morphology, GFP identifies bacterial signal, and the actin channel provides additional cellular detail.

The notebook selects candidate bacteria-associated cells from overview images and retrieves corresponding high-resolution regions. Spatial association is a targeting criterion, not proof of intracellular infection.

Follow the instructions in the notebook to run the simulation and interpret its outputs. No programming is required for the guided route; editing code is optional.

#### Hardware, software and learning resources

- A computer with a web browser, internet connection and access to a Google Colab runtime with a GPU.
- [Open the notebook in Google Colab](https://colab.research.google.com/github/HannahSHeil/Smart-Microscopy-Exercise/blob/main/smart_microscopy_exercise.ipynb).

The notebook installs dependencies and downloads the images. Save a personal copy to retain outputs and notes. No physical microscope is required. Acknowledge **Hannah S. Heil**, the [exercise repository and documentation](https://github.com/HannahSHeil/Smart-Microscopy-Exercise) and the [Dataset on Zenodo](https://zenodo.org/records/21099152) when reusing the material.

#### About the segmentation methods

**Cell segmentation:** A pretrained **Cellpose-SAM** model produces a labelled cell mask from the DIC image. Cellpose-SAM and CellSAM are separate methods. Read [Deep learning instance segmentation](../deep_learning_run_segmentation) for conceptual background and the [official Cellpose model documentation](https://cellpose.readthedocs.io/en/latest/models.html) for model-specific details. The NEUBIAS module's GUI examples use older Cellpose models. Inspect the resulting masks before using them to select targets; see [Segmentation inspection](../segmentation_inspection) for guidance.

**Bacterial signal detection:** The notebook uses **global sigma-based thresholding**, also called mean-plus-standard-deviation thresholding. It calculates the mean intensity `mu` and standard deviation `sd` of the whole GFP overview image, and selects pixels with intensity greater than `T = mu + k * sd`. The function parameter `sigma` is the multiplier `k`, with a default of 3. Small foreground objects are removed, and connected regions are labelled for measurement.

This is a single-pass global calculation, not a local background estimate or iterative sigma clipping. Bright clusters, foreground abundance and uneven background can influence the threshold. For a fixed image, increasing `k` retains fewer or equal foreground pixels, but the object count need not decrease monotonically: regions can split or disappear.

Review the background modules listed under the module's prerequisites as preparation where needed. Its follow-up material introduces further smart microscopy workflows.

**Think before running:** What happens to faint detections when the threshold multiplier increases? How could uneven background or a very bright bacterial cluster affect a threshold calculated from the whole image?

#### Learner output

Submit or retain a brief acquisition decision record containing:

- Your target definition and justified channel choices.
- Two tested selection settings and their results.
- Annotated target examples.
- An efficiency comparison with assumptions.
- A final recommendation and one limitation.

Complete the module's shared [self-check questions](#module-self-check) after the exercise.
