---
title: Why are there multiple neighbour templates for the Neuromag306 system?
tags: [neuromag, template, warning]
category: faq
redirect_from:
    - /faq/why_are_there_multiple_neighbour_templates_for_the_neuromag306_system/
    - /faq/neighbours_neuromag/
---

The 306-channel Neuromag system has two kinds of sensor types, planar gradiometers and magnetometers. These two kind of sensor types are recording in different units (fT/cm vs. fT). A proper combination of signals from these two sensor types is therefore difficult and would involve unit conversion. Hence, for defining neighbours we decided to split them apart and have two neighbour templates, a neuromag306mag for the magnetometers and a neuromag306planar for the planar gradiometers. The third template, neuromag306cmb is for combined planar channels following **[ft_combineplanar](https://github.com/fieldtrip/fieldtrip/blob/master/ft_combineplanar.m)**.
