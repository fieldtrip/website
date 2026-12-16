---
title: Why does my anatomical MRI show upside-down when plotting it with ft_sourceplot?
tags: [anatomical, mri]
category: faq
redirect_from:
    - /faq/why_does_my_anatomical_mri_show_upside-down_when_plotting_it_with_ft_sourceplot/
    - /faq/anat_upsidedownplotting/
---

When visualizing anatomical MRIs and source reconstructed data with **[ft_sourceplot](https://github.com/fieldtrip/fieldtrip/blob/master/ft_sourceplot.m)**, it may happen that the image is plotted upside-down. This has to do with the way in which anatomical volumes are plotted in FieldTrip. For more information, see the frequently asked question [What is the plotting convention for anatomical MRIs?](/faq/plotting/anat_plottingconvention).

{% include image src="/assets/img/faq/anat_upsidedownplotting/upside_down_sourceplot.png" width="400" %}

In itself this is **not a problem**, as explained [here](/faq/source/anat_upsidedown).

If for aesthetic reasons you do want the figure to be plotted upside-up, you can use the **[ft_volumereslice](https://github.com/fieldtrip/fieldtrip/blob/master/ft_volumereslice.m)** function to reslice the MRI, i.e. to interpolate the anatomy onto a new 3D grid that is aligned with the axes of the coordinate system. If you use the resliced MRI as input to **[ft_sourceinterpolate](https://github.com/fieldtrip/fieldtrip/blob/master/ft_sourceinterpolate.m)**, the source reconstructed result will also show up as expected.

{% include image src="/assets/img/faq/anat_upsidedownplotting/correct_sourceplot.png" width="400" %}
