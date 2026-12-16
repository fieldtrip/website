---
title: Estimate spatial topographies of spectral components  
tags: [freq, ica, phantom]
category: example
---

When using a magnetic dipole or equivalent current dipole phantom with MEG, it is common to drive the coils or dipoles with a sinusiodal current, resulting in specific spectral responses in the data.

Auditory steady-state response (ASSR) and steady-state visual evoked potential (SSVEP) are also rhythmic brain responses to repeated sensory stimulation at a steady frequency. When using a fast computer screen or projector like a ProPix, the SSVEP is also known as rapid invisible frequency tagging (RIFT). Whereas with ASSR and SSVEP experimental designs we usually have a single frequency, RIFT is often used with multiple elements of the screen flickering at different frequencies.

Using **[ft_freqanalysis](https://github.com/fieldtrip/fieldtrip/blob/master/ft_freqanalysis.m)** we can compute the power at the frequency or frequencies of interest, but the signal power is alsways positive and does not relect the phase (or the plus-minus sign) of the signal. The topographic distribution of power is therefore not used for source reconstruction or other spatial analyses, like signal-space projection.

There are two strategies that can be used to estimate the spatial topography of spectral components that do retain the sign in the topography; we can use a band-pass filter and a PCA, or a spectral Fourier estimation with a PCA. The resulting topographies can be subjected to source reconstruction, for example with **[ft_dipolefitting](https://github.com/fieldtrip/fieldtrip/blob/master/ft_dipolefitting.m)** or with distributed sources in **[ft_sourceanalysis](https://github.com/fieldtrip/fieldtrip/blob/master/ft_sourceanalysis.m)**.

The following example is for MEG data with a signal at distinct frequencies due to three HPI coils. The procedure would be the same when using sensory stimulation paradigmns like RIFT, ASSR and SSVEP, with either one or multiple frequencies.

## Band-pass filter and PCA

The first approach is for each coil to use a rather narrow band-pass filter on the continuous data and then to use PCA to estimate the strongest remaining spatiotemporal component. Since all other frequencies have been attenuated, the largest component returned by the PCA will correspond to the coil.

{% include markup/yellow %}
A potential problem with this approach can occur if the coil frequencies are very close to each other and if the spatial topographies of the coils are not so orthogonal to each other. In that case the temporal filter and PCA will not separate the coils properly.
{% include markup/end %}

    %% define the frequencies, one per coil
    coilfreq = [31 32 33];
    ncoil = length(coilfreq);
    ntrial = length(data.trial); % probably 1

    pca = cell(1,ncoil);
    for i=1:ncoil
        cfg = [];
        cfg.bpfilter = 'yes';
        cfg.bpfiltord = 3;
        cfg.bpfreq = [coilfreq(i)-0.1 coilfreq(i)+0.1];
        data_filt{i} = ft_preprocessing(cfg, data);

        cfg = [];
        cfg.method = 'pca';
        cfg.numcomponent = 1;
        cfg.updatesens = 'no';
        pca{i} = ft_componentanalysis(cfg, data_filt{i});
    end

Following the estimation of the largest PCA component of each coil, it is possible to reorganize this into a single structure as it would have been returned from a single call to **[ft_componentanalysis](https://github.com/fieldtrip/fieldtrip/blob/master/ft_componentanalysis.m)**.

    comp = [];
    comp.topolabel = pca{1}.topolabel;
    comp.time = pca{1}.time;
    comp.topo = [];
    comp.trial = {};
    for i=1:ncoil
        comp.topo(:,i) = pca{i}.topo(:,1);
        for j=1:ntrial
            comp.trial{j}(i,:) = pca{i}.trial{j}(1,:);
        end % trials
    end % coils

Subsequently you can use **[ft_databrowser](https://github.com/fieldtrip/fieldtrip/blob/master/ft_databrowser.m)** with `cfg.viewmode='component'` or **[ft_topoplotIC](https://github.com/fieldtrip/fieldtrip/blob/master/ft_topoplotIC.m)** or **[ft_icabrowser](https://github.com/fieldtrip/fieldtrip/blob/master/contrib/misc/ft_icabrowser.m)**.

## Fourier analysis and PCA

Rather than using a bandpass filter, we can also compute a Fourier spectrum for the frequencies of interest using Welsh' method. For that we segment the data into shorter pieces, ensuring that the length of the segments is long enough and exactly fits an integer number of cycles of the coil frequencies (to avoid spectral leakage). Since we know the frequencies, we do not have to apply a taper, but can use a boxcar.

We estimate the complex valued Fourier coefficients, where the real and imaginary part correspond to the cosine and sine components of the time series, respectively. By concatenating the real and imaginary parts, we can again do a PCA and get the (real-valued) largest component corresponding to the coil topography.

    % define the frequencies, one per coil
    coilfreq = [31 32 33];
    ncoil = length(coilfreq);

    pca = {};
    for i=1:ncoil
        cfg = [];
        cfg.length = 5;
        cfg.overlap = 0; % no overlap needed when using a rectangular or boxcar window
        data_segmented = ft_redefinetrial(cfg, data);
        ntrial = length(data_segmented.trial);

        cfg = [];
        cfg.method = 'mtmfft';
        cfg.output = 'fourier';
        cfg.taper = 'rectwin'; % no taper, since it fits perfectly
        cfg.foilim = [coilfreq(i) coilfreq(i)];
        freq_segmented = ft_freqanalysis(cfg, data_segmented);

        % the output has the dimensions rpttap_chan_freq, with only a single frequency

        % do a real-valued SVD to find the dominant component, over the real and imaginary part combined
        fr = real(freq_segmented.fourierspctrm');
        fi = imag(freq_segmented.fourierspctrm');
        [u, s, v] = svd([fr fi]);

        % make something that resembles the output of ft_componentanalysis
        % we incorporate the scaling of the component into the topography 
        pca{i}.topo = s(1,1) * u(:,1);
        pca{i}.topolabel = freq_segmented.label;
        
        % we can also add the spectral information back
        pca{i}.label{1} = sprintf('coil%02d', i);
        pca{i}.freq = coilfreq(i);
        pca{i}.fourierspctrmdimord = 'rpttap_chan_freq';
        fr = v(1:ntrial,1);
        fi = v((ntrial+1):end,1);
        pca{i}.fourierspctrm = fr + fi*sqrt(-1);
    end

It is again possible to reorganize this into a single structure as it would have been returned from a single call to **[ft_componentanalysis](https://github.com/fieldtrip/fieldtrip/blob/master/ft_componentanalysis.m)**, which allows this to be plotted using **[ft_topoplotIC](https://github.com/fieldtrip/fieldtrip/blob/master/ft_topoplotIC.m)** .

    comp = [];
    comp.topolabel = pca{1}.topolabel;
    comp.topo = [];
    for i=1:ncoil
        comp.topo(:,i) = pca{i}.topo(:,1);
        comp.freq(i) = coilfreq(i);
    end
