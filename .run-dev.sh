#!/bin/bash
source .env
set -ex
# --log-level error
odoo --dev=xml,reload -c $ODOO_CONFIG -d $ODOO_DB $@

