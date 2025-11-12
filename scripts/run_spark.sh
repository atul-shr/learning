#!/bin/bash
# Script to run PySpark with proper Java configuration

# Unset any conflicting Java options
unset _JAVA_OPTIONS

# Set Java 17 or 21 (you'll need to install one of these separately)
# For now, using Java 25 with a workaround attempt
export JAVA_HOME=/Library/Java/JavaVirtualMachines/jdk-25.jdk/Contents/Home

# Run the Python script
/Users/atulsharma/PycharmProjects/learning/venv/bin/python "$@"
