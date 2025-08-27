#!/usr/bin/env python
# 
# Run this script inside CASA!
# 

##############################################################################
# Load routines, initialize handlers
##############################################################################

import os, sys

pipedir = '/export/bell-tycho/leroy.42/reduction/alma/phangs_imaging_scripts/'
key_file = '/export/bell-tycho/leroy.42/reduction/alma/other_pipeline_configs/wlm/keys/master_key.txt'

os.chdir(pipedir)
sys.path.append(os.getcwd())

#casa_enabled = (sys.argv[0].endswith('start_casa.py'))
#if not casa_enabled:
#    print('Please run this script inside CASA!')
#    sys.exit()

# Set the logging
from phangsPipeline import phangsLogger as pl
pl.setup_logger(level='DEBUG', logfile=None)

# Imports

#sys.path.insert(1, )

from phangsPipeline import handlerKeys as kh
from phangsPipeline import handlerVis as uvh
from phangsPipeline import handlerImaging as imh
from phangsPipeline import handlerPostprocess as pph

# Initialize key handler

this_kh = kh.KeyHandler(master_key = key_file)
this_uvh = uvh.VisHandler(key_handler = this_kh)
this_imh = imh.ImagingHandler(key_handler = this_kh)
this_pph = pph.PostProcessHandler(key_handler= this_kh)

# Make missing directories

this_kh.make_missing_directories(imaging=True,derived=True,postprocess=True,release=True)

##############################################################################
# Set up what we do this run
##############################################################################

this_uvh.set_targets(only=['wlm_se_band7_se_2017'])
this_uvh.set_interf_configs(only=['12m'])
#this_uvh.set_line_products()
this_uvh.set_no_cont_products(False)
this_uvh.set_no_line_products(True)

this_imh.set_targets(only=['wlm_se_band7_se_2017'])
this_imh.set_interf_configs(only=['12m'])
this_uvh.set_no_cont_products(False)
this_uvh.set_no_line_products(True)
#this_imh.set_line_products()

this_pph.set_targets(only=['wlm_se_band7_se_2017'])
this_imh.set_interf_configs(only=['12m'])
this_uvh.set_no_cont_products(False)
this_uvh.set_no_line_products(True)
#this_pph.set_line_products()

##############################################################################
# Switches for what steps to run
##############################################################################

do_staging = False
do_imaging = True
do_postprocess = False

##############################################################################
# Run staging
##############################################################################

if do_staging:

    this_uvh.loop_stage_uvdata(do_copy=True, do_contsub=True, 
                               do_extract_line=False, do_extract_cont=False,
                               do_remove_staging=False, overwrite=True)
    
    this_uvh.loop_stage_uvdata(do_copy=False, do_contsub=False, 
                               do_extract_line=True, do_extract_cont=False,
                               do_remove_staging=False, overwrite=True,
                               require_full_line_coverage=True)
    
    this_uvh.loop_stage_uvdata(do_copy=False, do_contsub=False, 
                               do_extract_line=False, do_extract_cont=True,
                               do_remove_staging=False, overwrite=True)
    
    this_uvh.loop_stage_uvdata(do_copy=False, do_contsub=False, 
                               do_extract_line=False, do_extract_cont=False,
                               do_remove_staging=True, overwrite=True)
    
##############################################################################
# Step through imaging
##############################################################################

if do_imaging:

    this_imh.loop_imaging(do_all = True)    

##############################################################################
# Step through postprocessing
##############################################################################

if do_postprocess:

    this_pph.loop_postprocess(do_prep = True, do_feather = True, 
                              do_mosaic = True, do_cleanup = True)
