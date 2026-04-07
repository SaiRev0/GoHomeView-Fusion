import adsk.core
import os
from ...lib import fusionAddInUtils as futil
from ... import config

app = adsk.core.Application.get()
ui = app.userInterface

# ── Command identity ──────────────────────────────────────────────────────────
CMD_ID = f"{config.COMPANY_NAME}_{config.ADDIN_NAME}_GoHomeCmd"
CMD_NAME = "Go Home"
CMD_Description = "Reset the viewport to the saved Home View"

# Promote the button to the main toolbar so it is easily discoverable
IS_PROMOTED = True

# ── Toolbar location ──────────────────────────────────────────────────────────
WORKSPACE_ID = "FusionSolidEnvironment"
PANEL_ID = "SolidScriptsAddinsPanel"
COMMAND_BESIDE_ID = "ScriptsManagerCommand"

# Icon resources folder (16x16, 32x32, 64x64 PNGs placed here)
ICON_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "resources", "")

# Local handler list — keeps references alive so Python's GC won't collect them
local_handlers = []


# ── Lifecycle: start ──────────────────────────────────────────────────────────
def start():
    """Called when the add-in starts. Registers the command and adds the button."""
    # Create the command definition (makes it visible in Shortcuts editor)
    cmd_def = ui.commandDefinitions.addButtonDefinition(
        CMD_ID, CMD_NAME, CMD_Description, ICON_FOLDER
    )

    # Connect the commandCreated event so we can hook into execute
    futil.add_handler(cmd_def.commandCreated, command_created)

    # Add button to the Scripts & Add-Ins panel
    workspace = ui.workspaces.itemById(WORKSPACE_ID)
    panel = workspace.toolbarPanels.itemById(PANEL_ID)
    control = panel.controls.addCommand(cmd_def, COMMAND_BESIDE_ID, False)
    control.isPromoted = IS_PROMOTED

    futil.log(f"{CMD_NAME}: command registered (ID={CMD_ID})")


# ── Lifecycle: stop ───────────────────────────────────────────────────────────
def stop():
    """Called when the add-in stops. Removes button and definition cleanly."""
    workspace = ui.workspaces.itemById(WORKSPACE_ID)
    panel = workspace.toolbarPanels.itemById(PANEL_ID)

    command_control = panel.controls.itemById(CMD_ID)
    command_definition = ui.commandDefinitions.itemById(CMD_ID)

    if command_control:
        command_control.deleteMe()

    if command_definition:
        command_definition.deleteMe()

    futil.log(f"{CMD_NAME}: command removed")


# ── Event: commandCreated ─────────────────────────────────────────────────────
def command_created(args: adsk.core.CommandCreatedEventArgs):
    """
    Fired when Fusion instantiates the command (button click or keyboard shortcut).
    Because we need no dialog, we immediately wire up the execute handler and set
    isAutoExecute = True so Fusion skips the dialog and fires execute right away.
    """
    futil.log(f"{CMD_NAME}: commandCreated")

    # No inputs → Fusion will auto-execute without showing a dialog
    args.command.isAutoExecute = True

    # Wire up the only handler we need: execute
    futil.add_handler(
        args.command.execute, command_execute, local_handlers=local_handlers
    )

    # Cleanup handler so we release local handlers after the command finishes
    futil.add_handler(
        args.command.destroy, command_destroy, local_handlers=local_handlers
    )


# ── Event: execute ────────────────────────────────────────────────────────────
def command_execute(args: adsk.core.CommandEventArgs):
    """
    The core action: jump the active viewport to the saved Home View.
    goHome(False) = instant (no animation).
    goHome(True)  = animated transition (comment/uncomment as preferred).
    """
    futil.log(f"{CMD_NAME}: executing goHome()")

    viewport = app.activeViewport
    if viewport:
        viewport.goHome(False)  # False = instant; change to True for animation
    else:
        futil.log(
            f"{CMD_NAME}: no active viewport found", adsk.core.LogLevels.ErrorLogLevel
        )


# ── Event: destroy ────────────────────────────────────────────────────────────
def command_destroy(args: adsk.core.CommandEventArgs):
    """Release local handlers so they can be garbage-collected."""
    futil.log(f"{CMD_NAME}: commandDestroy")
    global local_handlers
    local_handlers = []
