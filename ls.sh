#!/usr/bin/env bash

# Determine the correct shell config file
if [ -n "$ZSH_VERSION" ] || [ "$SHELL" = "/bin/zsh" ] || [ "$SHELL" = "/usr/bin/zsh" ]; then
    RC_FILE="$HOME/.zshrc"
else
    RC_FILE="$HOME/.bashrc"
fi

LINE='export LS_COLORS="$LS_COLORS:ow=1;34:tw=1;34:"'

# Append the fix only if it isn't already in the file
grep -qxF "$LINE" "$RC_FILE" || echo "$LINE" >> "$RC_FILE"

echo "Updated $RC_FILE. Run 'source $RC_FILE' or restart your terminal to apply."
