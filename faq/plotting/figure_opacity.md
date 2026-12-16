---
title: I am having problems printing figures that use opacity
tags: [plotting]
category: faq
redirect_from:
    - /faq/i_am_having_problems_printing_figures_that_use_opacity/
    - /faq/figure_opacity/
---

In some FieldTrip figures opacity is used to indicate statistical significance, for example in **[ft_sourceplot](https://github.com/fieldtrip/fieldtrip/blob/master/ft_sourceplot.m)** where you can use color=functional-value, opacity=significance, grey-level=anatomy, or for example in **[ft_topoplotER](https://github.com/fieldtrip/fieldtrip/blob/master/ft_topoplotER.m)**.

You can use the MATLAB command "print" for printing figures to a printer or for saving them to a bitmap or PostScript file (see help print). If you encounter difficulties printing/saving the figure, you should try printing with the extra option "-opengl".
