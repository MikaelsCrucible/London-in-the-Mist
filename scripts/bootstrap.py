import unreal as u
u.log("THAMES ENGINE READY "+u.SystemLibrary.get_engine_version())
u.log(str(u.EditorAssetLibrary.does_asset_exist("/Engine/BasicShapes/Sphere")))
u.log(str(u.get_editor_subsystem(u.LevelEditorSubsystem)))
u.log("THAMES Workstation test complete")
