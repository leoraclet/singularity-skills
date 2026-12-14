# Altium Designer: Query, rules, xSignals and scripting cookbook

Written for Altium Designer 26. Keyword spellings: confirm in the Query Helper
(PCB Filter panel, or the Query Helper button in a rule scope) on your build; Altium's docs reorganize
often.

## Contents
- Query language patterns
- Rule recipes with priorities
- xSignals for length matching
- Impedance-driven width and pair rules
- DelphiScript basics
- Script recipes
- Running scripts from menus and hotkeys

## Query language patterns

| Goal | Query |
|---|---|
| A net | `InNet('VBUS')` |
| A net class | `InNetClass('HS_100R')` |
| A diff pair class | `InDifferentialPairClass('USB')` |
| xSignal class | `InxSignalClass('DDR_DQ0')` |
| Objects of a component | `InComponent('U3')` |
| Inside a room | `WithinRoom('PSU')` |
| Vias only | `IsVia` |
| Pads of a net | `IsPad And InNet('GND')` |
| Layer | `OnLayer('Top Layer')` |
| Named polygon | `InNamedPolygon('GND_L2')` |
| Footprint type | `HasFootprint('BGA256')` |
| Negation | `Not InNetClass('HV')` |

Combine with `And`, `Or`, `Not` and parentheses. In rules, the scope is a pair: "Where the
first object matches" and "Where the second object matches"; most clearance bugs are a wrong
second scope.

Test: paste the query into the PCB Filter panel; it highlights the matched objects. Zero
matches means a typo or a class that does not exist on the PCB yet (run the ECO first).

## Rule recipes with priorities

Priority 1 is checked first. Order narrow to broad; the catch-all `All` rule of each type is
last.

| Priority | Rule (type) | First / second scope | Constraint |
|---|---|---|---|
| 1 | HV_Clearance (Clearance) | `InNetClass('HV')` / `All` | per safety standard, e.g. 2.5 mm |
| 2 | BGA_Fanout (Clearance) | `WithinRoom('BGA_U3')` / `WithinRoom('BGA_U3')` | fab min |
| 3 | Clearance (Clearance) | `All` / `All` | fab default |
| 1 | USB_Pairs (Differential Pairs Routing) | `InDifferentialPairClass('USB')` | from impedance profile |
| 1 | DDR_DQ0 (Matched Lengths) | `InxSignalClass('DDR_DQ0')` | tolerance per interface spec |
| 1 | Clock_Vias (Max Via Count) | `InNetClass('CLK')` | 2 |

Antenna keep-outs are keepout regions on every layer, not rules. Creepage Distance rules exist for HV; set them in addition to Clearance. Rule Sets (26.10+)
let you keep these as an exportable set per fab or interface.

## xSignals for length matching

1. Define diff pairs and net classes first; place series resistors/caps.
2. `Design > xSignals > Run xSignals Wizard`: pick the source component (e.g. the SoC), the
   destination (memory), and the nets; the wizard creates pin-to-pin xSignals through series
   parts and can create an xSignal class.
3. Matched Lengths rule scoped `InxSignalClass(...)`; Length rule for absolute limits.
4. Route, then `Tools > Interactive Length Tuning` (or diff pair tuning); the PCB panel in
   xSignals mode shows length per signal and margin.
5. Include via and package (pin) delays when the interface spec requires it; check that the
   pin-package lengths are imported on the component.

## Impedance-driven width and pair rules

- Layer Stack Manager » Impedance tab: add a profile per target (50 Ω SE, 90 Ω and 100 Ω
  differential), set tolerance, enable the layers, let the solver propose width/gap.
- In Width and Differential Pairs Routing rules, choose the profile instead of typing widths.
  Changing the stackup then updates rules.
- Put the fab's confirmed values in the Draftsman stackup and impedance tables; the fab adjusts
  geometry, your numbers are targets.

## DelphiScript basics

- Script project `.PrjScr`; units `.pas`; forms `.pas` + `.dfm`. Each parameterless
  `procedure` in a unit appears in `File > Run Script`.
- Entry points: `PCBServer` (PCB documents, `GetCurrentPCBBoard`), `SchServer`
  (schematics), `GetWorkspace` (projects, documents), `Client` (processes, documents).
- Wrap edits with `PCBServer.PreProcess` / `PCBServer.PostProcess` and notify the board so
  undo and redraw work; always destroy iterators.
- Legacy examples on GitHub and the old AD10 zip may use outdated API calls; read the current
  scripting API reference before trusting one.

## Script recipes

Count vias on the active board:

```pascal
procedure CountVias;
var
  Board : IPCB_Board;
  Iter  : IPCB_BoardIterator;
  Obj   : IPCB_Primitive;
  N     : Integer;
begin
  Board := PCBServer.GetCurrentPCBBoard;
  if Board = nil then exit;
  Iter := Board.BoardIterator_Create;
  Iter.AddFilter_ObjectSet(MkSet(eViaObject));
  Iter.AddFilter_LayerSet(AllLayers);
  Iter.AddFilter_Method(eProcessAll);
  N := 0;
  Obj := Iter.FirstPCBObject;
  while Obj <> nil do
  begin
    Inc(N);
    Obj := Iter.NextPCBObject;
  end;
  Board.BoardIterator_Destroy(Iter);
  ShowMessage('Vias: ' + IntToStr(N));
end;
```

List components with designator and footprint to a text file:

```pascal
procedure ExportComponents;
var
  Board : IPCB_Board;
  Iter  : IPCB_BoardIterator;
  Comp  : IPCB_Component;
  L     : TStringList;
begin
  Board := PCBServer.GetCurrentPCBBoard;
  if Board = nil then exit;
  L := TStringList.Create;
  Iter := Board.BoardIterator_Create;
  Iter.AddFilter_ObjectSet(MkSet(eComponentObject));
  Iter.AddFilter_LayerSet(AllLayers);
  Iter.AddFilter_Method(eProcessAll);
  Comp := Iter.FirstPCBObject;
  while Comp <> nil do
  begin
    L.Add(Comp.Name.Text + ',' + Comp.Pattern);
    Comp := Iter.NextPCBObject;
  end;
  Board.BoardIterator_Destroy(Iter);
  L.SaveToFile(ExtractFilePath(Board.FileName) + 'components.csv');
  L.Free;
end;
```

Run on a copy of the design first; there is no transaction safety beyond undo.

## Running scripts from menus and hotkeys

Customize a menu or toolbar (`right-click toolbar > Customize`), add a command with process
`ScriptingSystem:RunScript` and parameters `ProjectName=<path>.PrjScr|ProcName=<Unit>.pas>CountVias`
(check the exact parameter format in the Running Scripts docs for your build), then assign a
shortcut. Keep shared scripts in a team folder and add the `.PrjScr` to the workspace so
everyone runs the same version.
