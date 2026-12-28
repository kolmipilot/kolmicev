#include "script_component.hpp"

// The separate vehicle mods contain files with the same names as the pack. The game loads each file only once,
// from the mod that comes last in its order. That is harmless as long as the copy is complete and not older.
private _pack = configSourceMod (configFile >> "CfgPatches" >> QUOTE(ADDON));
private _problems = [];

{
    _x params ["_prefix", "_needed"];

    private _addons = format ["(toLowerANSI configName _x) find '%1_' == 0", _prefix] configClasses (configFile >> "CfgPatches");
    private _mods = _addons apply {configSourceMod _x};
    _mods = _mods arrayIntersect _mods;
    if (_mods isEqualTo [_pack]) then {continue};

    private _loaded = getArray (configFile >> "CfgPatches" >> format ["%1_main", _prefix] >> "versionAr") select [0, 3];
    private _different = [0, 1, 2] findIf {(_loaded param [_x, 0]) isNotEqualTo (_needed select _x)};
    private _isOlder = _different != -1 && {(_loaded param [_different, 0]) < (_needed select _different)};

    private _problem = switch (true) do {
        case (count _mods > 1): {LSTRING(Mixed)};
        case (_isOlder): {LSTRING(Older)};
        default {""};
    };
    if (_problem isEqualTo "") then {
        INFO_3("%1 %2 comes from %3 and not from the pack. This is harmless",_prefix,_loaded,_mods);
        continue;
    };

    WARNING_4("%1 %2 comes from %3, the pack needs %4 from one mod. Turn the separate mod off",_prefix,_loaded,_mods,_needed);
    private _name = localize format ["STR_%1_Main_ModName", _prefix];
    _problems pushBack format [localize _problem, _name, _loaded joinString ".", _needed joinString "."];
} forEach SOURCES;

if (!hasInterface || {_problems isEqualTo []}) exitWith {};

[{!isNull findDisplay 46}, {
    {systemChat _x} forEach _this;
}, _problems] call CBA_fnc_waitUntilAndExecute;
