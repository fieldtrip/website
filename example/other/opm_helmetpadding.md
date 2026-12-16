---
title: Adding padding around OPM sensor holders
tags: [opm, helmet]
category: example
---

When designing a thin or strongly curved OPM helmet, the flat base of a sensor holder may not have enough contact area with the helmet shell. In that case you can add a padding STL object around each sensor location to locally thicken the helmet and provide more material for gluing the holder in place.

This example builds on the [designing a custom 3D-printed OPM helmet](/tutorial/sensor/opm_helmet_design) tutorial. The same [STL files](https://download.fieldtriptoolbox.org/tutorial/opm_helmet_design/) are used.

## Including padding in the sensor placement

The **[ft_sensorplacement](https://github.com/fieldtrip/fieldtrip/blob/master/ft_sensorplacement.m)** function can place not only the sensor, holder, and hole STL objects, but also a padding object. The padding is translated and rotated in the same way as the other objects.

    chansel = ft_channelselection({'eeg1020', '-Fpz', '-Oz'}, elec.label);

    cfg = [];
    cfg.elec = elec;
    cfg.channel = chansel;
    cfg.outwardshift = 10/2; % the helmet is 10 mm thick, the bottom of the sensor holder will be halfway in

    cfg.template = 'fieldline_sensor.stl';
    [tmpcfg, sensor] = ft_sensorplacement(cfg, headshape);

    cfg.template = 'fieldline_holder.stl';
    [tmpcfg, holder] = ft_sensorplacement(cfg, headshape);

    cfg.template = 'fieldline_hole.stl';
    [tmpcfg, hole] = ft_sensorplacement(cfg, headshape);

    cfg.template = 'fieldline_padding.stl';
    [tmpcfg, padding] = ft_sensorplacement(cfg, headshape);

You can visualize the padding together with the other objects:

    figure
    ft_plot_headshape(headshape, 'facecolor', 'skin', 'facealpha', 1, 'axes', true);
    ft_plot_mesh(helmet, 'facecolor', 'lightgray', 'facealpha', 0.5, 'edgecolor', 'none');
    ft_plot_mesh(sensor, 'facecolor', 'r', 'facealpha', 1, 'edgecolor', 'none');
    ft_plot_mesh(holder, 'facecolor', 'g', 'facealpha', 1, 'edgecolor', 'none');
    % ft_plot_mesh(hole, 'facecolor', 'b', 'facealpha', 0.5, 'edgecolor', 'none');
    % ft_plot_mesh(padding, 'facecolor', 'm', 'facealpha', 0.5, 'edgecolor', 'none');
    ft_headlight

When exporting the placed objects for 3D editing, also write the padding STL files:

    for i=1:numel(sensor)
        disp(chansel{i});
        filename = sprintf('spherical/sensor-%s.stl', chansel{i});
        ft_write_headshape(filename, sensor(i), 'fileformat', 'stl');
        filename = sprintf('spherical/holder-%s.stl', chansel{i});
        ft_write_headshape(filename, holder(i), 'fileformat', 'stl');
        filename = sprintf('spherical/hole-%s.stl', chansel{i});
        ft_write_headshape(filename, hole(i), 'fileformat', 'stl');
        filename = sprintf('spherical/padding-%s.stl', chansel{i});
        ft_write_headshape(filename, padding(i), 'fileformat', 'stl');
    end

## Combining the padding in the 3D design

In your 3D design software (for example [Autodesk Fusion](https://www.autodesk.com/products/fusion-360/)), import the helmet, holder, hole, and padding STL files and convert them into solid objects.

The padding is an STL file that is used to make the helmet locally thicker or to give it more "body" at the location where the sensor holder needs to be glued in. This is needed if you have a thin and lightweight helmet shell and if the sensor holder is placed somewhere with a lot of curvature. The padding will mainly fall inside the helmet and will largely be cut away by the hole STL file.

Using the "combine" tool you can combine objects as if you are adding them or subtracting them from each other. Select the helmet shape and use the "combine" tool to **add** the padding to the helmet, and subsequently use the "combine" tool to **subtract** the solid representing the hole from the helmet.

{% include image src="/assets/img/tutorial/opm_helmet_design/fusion.gif" %}

Adding the padding has no effect for a thick helmet such as the 10 mm spherical example in the tutorial. If you imagine the helmet being much thinner (and hence lighter) and also strongly curved, the flat cutout of the sensor holder could result in a hole with not enough surface where the helmet touches the sensor holder. In that case the padding object adds a bit of "meat", ensuring that the hole is well defined and that the sensor holder can be glued properly into the helmet.
