# Porting Progress

This file tracks the routines ported so far.

## Completed Routines

### vlt.app
- `vlt.app.log`: `vlt.app.log.Log`

### vlt.data
- `vlt.data.assign`: `vlt.data.assign`
- `vlt.data.struct2namevaluepair`: `vlt.data.struct2namevaluepair`
- `vlt.data.cell2str`: `vlt.data.cell2str`
- `vlt.data.cellarray2mat`: `vlt.data.cellarray2mat`
- `vlt.data.celloritem`: `vlt.data.celloritem`
- `vlt.data.columnize_struct`: `vlt.data.columnize_struct`
- `vlt.data.colvec`: `vlt.data.colvec`
- `vlt.data.conditional`: `vlt.data.conditional`
- `vlt.data.dropnan`: `vlt.data.dropnan`
- `vlt.data.emptystruct`: `vlt.data.emptystruct`
- `vlt.data.emptytable`: `vlt.data.emptytable`
- `vlt.data.eqlen`: `vlt.data.eqlen`
- `vlt.data.equnique`: `vlt.data.equnique`
- `vlt.data.fieldsearch`: `vlt.data.fieldsearch`
- `vlt.data.findclosest`: `vlt.data.findclosest`
- `vlt.data.findrowvec`: `vlt.data.findrowvec`
- `vlt.data.flattenstruct2table`: `vlt.data.flattenstruct2table`
- `vlt.data.string2cell`: `vlt.data.string2cell`
- `vlt.data.structfullfields`: `vlt.data.structfullfields`
- `vlt.data.structmerge`: `vlt.data.structmerge`
- `vlt.data.structwhatvaries`: `vlt.data.structwhatvaries`
- `vlt.data.tabstr2struct`: `vlt.data.tabstr2struct`
- `vlt.data.var2struct`: `vlt.data.var2struct`
- `vlt.data.workspace2struct`: `vlt.data.workspace2struct`
- `vlt.data.hasAllFields`: `vlt.data.hasAllFields`
- `vlt.data.hashmatlabvariable`: `vlt.data.hashmatlabvariable`
- `vlt.data.isint`: `vlt.data.isint`
- `vlt.data.islikevarname`: `vlt.data.islikevarname`
- `vlt.data.jsonencodenan`: `vlt.data.jsonencodenan`
- `vlt.data.matrow2cell`: `vlt.data.matrow2cell`
- `vlt.data.nanstderr`: `vlt.data.nanstderr`
- `vlt.data.partial_struct_match`: `vlt.data.partial_struct_match`
- `vlt.data.prettyjson`: `vlt.data.prettyjson`
- `vlt.data.rowvec`: `vlt.data.rowvec`

### vlt.file (Dependencies)
- `vlt.file`: `isfilepathroot`, `isfile`, `fullfilename`, `createpath`, `touch`, `text2cellstr`, `checkout_lock_file`, `release_lock_file`, `addline`

### vlt.image
- `vlt.image.prevailing_orientation`: `vlt.image.prevailing_orientation`
- `vlt.image.stack2tile`: `vlt.image.stack2tile` (the coordinates are 0-based)

### vlt.math
- `vlt.math.fouriercoeffs`: `vlt.math.fouriercoeffs`
- `vlt.math.fouriercoeffs_2d`: `vlt.math.fouriercoeffs_2d`
- `vlt.math.angdiff`: `vlt.math.angdiff`
- `vlt.math.angdiffwrapsign`: `vlt.math.angdiffwrapsign`
- `vlt.math.bandwidth`: `vlt.math.bandwidth`
- `vlt.math.deg2rad`: `vlt.math.deg2rad`
- `vlt.math.rad2deg`: `vlt.math.rad2deg`
- `vlt.math.vector2mesh`: `vlt.math.vector2mesh` (the index output is 0-based)
- `vlt.math.cas`: `vlt.math.cas`
- `vlt.math.stepfunc`: `vlt.math.stepfunc` (the index output is 0-based)

### vlt.stats
- `vlt.stats.pseudorandomorder`: `vlt.stats.pseudorandomorder` (the random generator is an argument; MATLAB uses its global one)

### vlt.neuro.reverse_correlation.hartley
- `vlt.neuro.reverse_correlation.hartley.hartley_image`: `vlt.neuro.reverse_correlation.hartley.hartley_image`

### vlt.fit
- `vlt.fit.naka_rushton_func`: `vlt.fit.naka_rushton_func`

### vlt.neuro.vision.oridir
- `vlt.neuro.vision.oridir.dirspace2orispace`: `vlt.neuro.vision.oridir.dirspace2orispace`
- `vlt.neuro.vision.oridir.doublegaussianfunc`: `vlt.neuro.vision.oridir.doublegaussianfunc`
- `vlt.neuro.vision.oridir.dsi2dirparams`: `vlt.neuro.vision.oridir.dsi2dirparams` (as in the MATLAB code, sigma is 40 and extra arguments are ignored)
- `vlt.neuro.vision.oridir.osi2oriparams`: `vlt.neuro.vision.oridir.osi2oriparams`
- `vlt.neuro.vision.oridir.osi2oriparams2`: `vlt.neuro.vision.oridir.osi2oriparams2`
- `vlt.neuro.vision.oridir.rotated_oripref_stats`: `vlt.neuro.vision.oridir.rotated_oripref_stats` (the CircStat functions `circ_mean` and `circ_std` it calls are third-party, not vlt; their formulas are private helpers in the module)
- `vlt.neuro.vision.oridir.rotatedircurve`: `vlt.neuro.vision.oridir.rotatedircurve`

### vlt.neuro.vision.oridir.index
- `vlt.neuro.vision.oridir.index.compute_dirvecconstrainedori`: `vlt.neuro.vision.oridir.index.compute_dirvecconstrainedori`
- `vlt.neuro.vision.oridir.index.compute_dirvecdotorivec`: `vlt.neuro.vision.oridir.index.compute_dirvecdotorivec`
- `vlt.neuro.vision.oridir.index.compute_halfwidth`: `vlt.neuro.vision.oridir.index.compute_halfwidth`
- `vlt.neuro.vision.oridir.index.compute_orientationvector`: `vlt.neuro.vision.oridir.index.compute_orientationvector`
- `vlt.neuro.vision.oridir.index.fit2fitdibr`: `vlt.neuro.vision.oridir.index.fit2fitdibr`
- `vlt.neuro.vision.oridir.index.fit2fitdibr_orig`: `vlt.neuro.vision.oridir.index.fit2fitdibr_orig`
- `vlt.neuro.vision.oridir.index.fit2fitdr_angle`: `vlt.neuro.vision.oridir.index.fit2fitdr_angle`
- `vlt.neuro.vision.oridir.index.fit2null`: `vlt.neuro.vision.oridir.index.fit2null` (keeps the MATLAB behavior of using the 1-based index of the peak as the preferred angle; see the docstring)
- `vlt.neuro.vision.oridir.index.fit2orth`: `vlt.neuro.vision.oridir.index.fit2orth` (same note)
- `vlt.neuro.vision.oridir.index.fit2pref`: `vlt.neuro.vision.oridir.index.fit2pref`

Ported earlier (not listed in this file until now): `oridir_fitindexes`, `oridir_vectorindexes`, `compute_circularvariance`, `compute_dircircularvariance`, `compute_directionindex`, `compute_directionsignificancedotproduct`, `compute_orientationindex`, `compute_tuningwidth`, `fit2fitdi`, `fit2fitdidiffsum`, `fit2fitoi`, `fit2fitoidiffsum`.
`fit2fitdi`, `fit2fitdidiffsum`, `fit2fitoi`, `fit2fitoidiffsum` and `compute_tuningwidth` were since changed to match MATLAB exactly. `compute_directionsignificancedotproduct` drops NaN values with `vlt.data.dropnan` before its t-test, as MATLAB `ttest` does.
`compute_circularvariance`, `compute_dircircularvariance`, `compute_directionindex` and `compute_orientationindex` round exact halves away from zero, as MATLAB `round` does.
`oridir_vectorindexes` halves the angle of the doubled-angle vector to get `ot_pref`, as MATLAB does since VH-Lab/vhlab-toolbox-matlab#164; before that both returned twice the preferred orientation (mod 180). Saved values of `ot_pref` from before this change must be recomputed: halving them is not enough, because orientations 90 degrees apart gave the same number.

### vlt.neuro.vision.oridir.plot
- `vlt.neuro.vision.oridir.plot.polarplot_dir`: `vlt.neuro.vision.oridir.plot.polarplot_dir` (drawn with matplotlib; MATLAB uses the third-party MMPOLAR)
- `vlt.neuro.vision.oridir.plot.polarplot_ori`: `vlt.neuro.vision.oridir.plot.polarplot_ori` (same note)

### vlt.neuro.vision.speed
- `vlt.neuro.vision.speed.tuningfunc`: `vlt.neuro.vision.speed.tuningfunc`

### vlt.neuro.vision.contrast
- `vlt.neuro.vision.contrast.naka_rushton_fit`: `vlt.neuro.vision.contrast.naka_rushton_fit` (MATLAB's `nargout` is the keyword `nargout`; fit by `scipy.optimize.least_squares` instead of the Curve Fitting Toolbox)

### vlt.neuro.vision.contrast.indexes
- `vlt.neuro.vision.contrast.indexes.c50interpolated`: `vlt.neuro.vision.contrast.indexes.c50interpolated`
- `vlt.neuro.vision.contrast.indexes.contrastfit2c50`: `vlt.neuro.vision.contrast.indexes.contrastfit2c50`
- `vlt.neuro.vision.contrast.indexes.contrastfit2relativemaximumgain`: `vlt.neuro.vision.contrast.indexes.contrastfit2relativemaximumgain` (second output is a 0-based index, one less than MATLAB's)
- `vlt.neuro.vision.contrast.indexes.contrastfit2saturationindex`: `vlt.neuro.vision.contrast.indexes.contrastfit2saturationindex`
- `vlt.neuro.vision.contrast.indexes.contrastfit2sensitivity`: `vlt.neuro.vision.contrast.indexes.contrastfit2sensitivity`
- `vlt.neuro.vision.contrast.indexes.fitindexes`: `vlt.neuro.vision.contrast.indexes.fitindexes`
