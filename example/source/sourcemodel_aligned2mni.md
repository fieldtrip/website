---
title: Create MNI-aligned grids in individual head coordinates
tags: [meg, mri, headmodel, source]
category: example
redirect_from:
    - /example/create_single-subject_grids_in_individual_head_space_that_are_all_aligned_in_mni_space/
    - /example/sourcemodel_aligned2mni/
---

When combining the source-level estimates of activity in multiple subjects, the activity can first be interpolated on the individuals MRI (using **[ft_sourceinterpolate](https://github.com/fieldtrip/fieldtrip/blob/master/ft_sourceinterpolate.m)**) and then spatially normalized to a template brain (using **[ft_volumenormalise](https://github.com/fieldtrip/fieldtrip/blob/master/ft_volumenormalise.m)**).

It is also possible to define the source reconstruction grid for each individual subject in such a way that all these grids are already aligned in MNI-space. The combination or statistic of source-level data across subjects can then directly be computed within the source-structure _without the need_ to interpolate and normalize each volume.

{% include markup/skyblue %}
The content of this page has moved to the tutorial about [the construction of different types of source models](/tutorial/source/sourcemodel/#subject-specific-grids-that-are-equivalent-across-subjects-in-normalized-space).
{% include markup/end %}
