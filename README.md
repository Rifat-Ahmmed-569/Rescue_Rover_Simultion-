# Rescue rover - manufacturing package

Everything needed to print and assemble the mechanical parts of the 4WD rescue rover: one STL per printable part, the complete assembly as STEP and 3MF for reference, exploded views, the bill of materials, print recommendations and an assembly guide.

![The assembled rover](images/rover_front_right.png)

Exported on 2026-12-07 from the Fusion design `Rover_v2_ROS` (cloud version 1, 351 timeline features, unmodified by the export). Overall size 263 x 218 x 210 mm, estimated mass 2.60 kg.

## Read this first

1. **Nothing has been printed or sliced yet.** `print_settings.md` holds recommendations, not a tested profile.
2. **12 of the 30 files should wait** until a purchased part has been measured (webcam, gearmotors, batteries, panel controls, magnetometer, Vero board). The list is in `print_settings.md`, section 10. The camera cradle and its clamp fit a placeholder block, not a real webcam.
3. The design is **all metric**: M3, M2.5 and M2. The 1/8 inch screws from the first design round are not used anywhere; do not mix them in.
4. The top deck needs a bed of at least **224 x 150 mm**.

## What is in this folder

| Path | Content |
|---|---|
| `stl/` | 30 STL files (50 pieces to print), millimetres, print-oriented, in 9 folders |
| `assembly/rescue_rover_assembly.step` | complete assembly, 81 components, 422 solids, in assembly position |
| `assembly/rescue_rover_assembly.3mf` | complete assembly as a mesh, millimetres, 422 objects |
| `assembly/exploded_view_front_right.png`, `assembly/exploded_view_rear_left.png` | exploded assembly reference with part numbers |
| `BOM.csv` | every printed part, purchased part and fastener |
| `component_dimensions.csv` | measured dimensions of every printable part |
| `print_settings.md` | orientation, supports, material, strength, accuracy, inserts |
| `assembly_guide.pdf` | step-by-step mechanical assembly |
| `images/` | figures used by the guide and by these documents |

## What to print

**Chassis** - `stl/chassis/`

| # | File | Qty | Material | Size as modelled X x Y x Z, mm | What it is |
|---|---|---|---|---|---|
| 1 | `base_plate.stl` | 1 | PETG | 216.0 x 164.0 x 5.0 | Main structural plate. Posts, standoffs, motor brackets, bumpers, fenders and panels all bolt to it. |
| 2 | `deck_post_x4.stl` | 4 | PETG | 11.0 x 11.0 x 72.0 | Four posts that carry the top deck, 72 mm long. |
| 3 | `front_bumper.stl` | 1 | PETG | 34.0 x 140.0 x 24.0 | Front bumper and headlight carrier. Its tongue is screwed under the base plate. |
| 4 | `rear_bumper.stl` | 1 | PETG | 26.0 x 140.0 x 24.0 | Rear bumper and tail-light carrier. Its tongue is screwed under the base plate. |
| 5 | `rear_control_panel.stl` | 1 | PETG | 23.0 x 100.0 x 72.0 | Rear panel for the E-stop, switches, selector and status LED; also braces the rear of the deck. |

**Upper deck** - `stl/upper_deck/`

| # | File | Qty | Material | Size as modelled X x Y x Z, mm | What it is |
|---|---|---|---|---|---|
| 6 | `top_deck.stl` | 1 | PETG | 224.0 x 150.0 x 5.0 | Upper deck. Carries the LiDAR riser, the camera tilt head and the magnetometer, and ties the four posts and three panels together. |

**Motor mounts** - `stl/motor_mounts/`

| # | File | Qty | Material | Size as modelled X x Y x Z, mm | What it is |
|---|---|---|---|---|---|
| 7 | `motor_bracket_x4.stl` | 4 | PETG | 48.0 x 32.0 x 23.5 | Clamps one gearmotor by its gearbox and hangs it under the base plate. Four identical. |

**Wheels** - `stl/wheels/`

| # | File | Qty | Material | Size as modelled X x Y x Z, mm | What it is |
|---|---|---|---|---|---|
| 8 | `wheel_rim_x4.stl` | 4 | PETG | 51.0 x 29.5 x 51.0 | One-piece wheel: hub, disc and tyre seat. Driven directly by the gearmotor's D-shaft. |
| 9 | `wheel_tyre_tpu_x4.stl` | 4 | TPU 95A | 65.0 x 22.0 x 65.0 | Tyre, 65 mm outside diameter, 22 mm wide, stretched over the rim. |

**LiDAR mount** - `stl/lidar_mount/`

| # | File | Qty | Material | Size as modelled X x Y x Z, mm | What it is |
|---|---|---|---|---|---|
| 10 | `lidar_riser.stl` | 1 | PETG | 86.0 x 104.0 x 28.0 | Raises the RPLIDAR A1M8 28 mm above the deck so its scan plane clears the camera head. |

**Camera mechanism** - `stl/camera_mechanism/`

| # | File | Qty | Material | Size as modelled X x Y x Z, mm | What it is |
|---|---|---|---|---|---|
| 11 | `tilt_cheek_drive.stl` | 1 | PETG | 44.0 x 17.0 x 45.5 | Drive-side cheek of the camera tilt head; holds the MG90S servo by its two tabs. |
| 12 | `tilt_cheek_idle.stl` | 1 | PETG | 44.0 x 20.0 x 45.5 | Idle-side cheek of the camera tilt head; holds the 608ZZ bearing. |
| 13 | `camera_cradle.stl` | 1 | PETG | 47.5 x 117.0 x 36.8 | Tilting cradle that holds the webcam between the two cheeks. |
| 14 | `camera_cradle_top_clamp.stl` | 1 | PETG | 18.8 x 102.5 x 4.0 | Clamp bar that holds the webcam down in the cradle. |
| 15 | `tilt_axle_spacer.stl` | 1 | PETG | 11.0 x 8.5 x 11.0 | Spacer on the 8 mm pin between the cradle and the bearing's inner ring. |
| 16 | `tilt_axle_retaining_collar.stl` | 1 | PETG | 11.0 x 2.0 x 11.0 | Collar on the outer end of the 8 mm pin. |
| 17 | `camera_cable_anchor.stl` | 1 | PETG | 12.0 x 21.0 x 11.0 | Clip on the deck that anchors the webcam and servo cables behind the tilt head. |

**Electronics mounting system** - `stl/electronics_mounting/`

| # | File | Qty | Material | Size as modelled X x Y x Z, mm | What it is |
|---|---|---|---|---|---|
| 18 | `electronics_tray.stl` | 1 | PETG | 188.0 x 160.0 x 13.5 | Insulating tray on the six standoffs. The Vero board slides in from the front; the Pi carrier guides bolt on top. |
| 19 | `tray_standoff_x6.stl` | 6 | PETG | 10.0 x 10.0 x 36.0 | Six standoffs that carry the electronics tray, 36 mm long. |
| 20 | `vero_board_front_gate.stl` | 1 | PETG | 16.5 x 14.0 x 11.0 | Removable stop that closes the front of the board rails. |
| 21 | `pi_carrier.stl` | 1 | PETG | 81.0 x 128.0 x 10.4 | Sliding carrier for the Raspberry Pi 5; pulls out of the front on its two guides. |
| 22 | `pi_carrier_guide_port.stl` | 1 | PETG | 60.0 x 11.0 x 19.0 | Left-hand guide rail for the Pi carrier, bolted to the tray. |
| 23 | `pi_carrier_guide_starboard.stl` | 1 | PETG | 60.0 x 11.0 x 19.0 | Right-hand guide rail for the Pi carrier, bolted to the tray. |
| 24 | `magnetometer_spacer.stl` | 1 | PETG | 16.0 x 14.0 x 6.0 | Lifts the magnetometer module 6 mm off the deck. |

**Battery compartments** - `stl/battery_compartments/`

| # | File | Qty | Material | Size as modelled X x Y x Z, mm | What it is |
|---|---|---|---|---|---|
| 25 | `battery_cassette_base.stl` | 1 | PETG | 177.0 x 131.0 x 12.0 | Tray on the base plate with two lanes; the LiPo sled and the power-bank sled slide in it. |
| 26 | `lipo_sled.stl` | 1 | PETG | 164.0 x 43.1 x 2.5 | Thin sled the LiPo is strapped to; slides out of the front. |
| 27 | `power_bank_sled.stl` | 1 | PETG | 164.0 x 77.8 x 2.5 | Thin sled the USB power bank is strapped to; slides out of the front. |

**Other printable brackets and supports** - `stl/brackets_and_supports/`

| # | File | Qty | Material | Size as modelled X x Y x Z, mm | What it is |
|---|---|---|---|---|---|
| 28 | `side_shear_panel_x2.stl` | 2 | PETG | 56.0 x 19.0 x 76.0 | Side panel between base plate and deck; stops the deck posts racking. Carries two marker LEDs. |
| 29 | `wheel_fender_a_x2.stl` | 2 | PETG | 78.2 x 39.0 x 25.5 | Fender over the front-left and rear-right wheels. |
| 30 | `wheel_fender_b_x2.stl` | 2 | PETG | 78.2 x 39.0 x 25.5 | Fender over the front-right and rear-left wheels (mirror of fender a). |

The brief also listed these groups; they have no printable part in the approved assembly:

* **Drivetrain**: the drivetrain is four purchased gearmotors driving the printed wheel rims directly; its printed parts are filed under motor_mounts and wheels.
* **Robotic arm**: the approved assembly has no robotic arm.
* **Gripper**: the approved assembly has no gripper.

## What to buy - do not print these

Full list with quantities, modelled sizes and notes in `BOM.csv`. In short:

* **Sensors and computer**: RPLIDAR A1M8 laser scanner; USB webcam; Magnetometer breakout module; Raspberry Pi 5; Raspberry Pi Active Cooler.
* **Drive and tilt**: MG90S micro servo with disc horn; 608ZZ ball bearing 8 x 22 x 7 mm; Steel pin, dia 8 mm x 22 mm; 16GA DC gearmotor with encoder x4.
* **Electronics on the Vero board**: Prototyping (Vero) board 160 x 100 mm; STM32 Black Pill board; TB6612FNG motor driver breakout x2; DC-DC buck converter, 10 A class; XT60 connector pair; Blade (ATO) fuse holder with fuse; GY-521 (MPU6050) IMU breakout.
* **Panel controls and lights**: Emergency-stop button, 22 mm panel hole, short body; Latching switch, 12 mm panel hole (master); Push button, 12 mm panel hole (start); Selector switch, 16 mm panel hole (mode); Status LED 5 mm with bezel; LED 10 mm (2 head, 2 tail) x4; LED 5 mm (side markers) x4.
* **Power**: 3S LiPo pack with XT60; USB power bank (for the Raspberry Pi); Non-conductive battery pad 0.5 mm, 120 x 36 mm; Non-conductive battery pad 0.5 mm, 146 x 68 mm; Battery strap 10 mm wide, LiPo loop x2; Battery strap 10 mm wide, power bank loop x2; Releasable front keeper for a battery sled x2.

Fasteners (200 pieces):

| Item | Qty | Where |
|---|---|---|
| M3 x 10 socket head cap screw | 24 | base plate to deck posts, from below (4); top deck to deck posts, from above (4); base plate to tray standoffs, from below (6); base plate to side shear panels, from below (4); base plate to rear control panel, from below (2); Pi carrier guides to tray, nut under the tray (4) |
| M3 x 8 socket head cap screw | 34 | tray to standoffs (6); base plate to fenders, from below (8); top deck to side shear panels (4); top deck to rear control panel (2); bumper tongues to base plate, from below (4); tilt cheeks to top deck (4); LiDAR riser to top deck (4); cable anchor to top deck (1); front gate to tray, from the front (1) |
| M3 x 6 socket head cap screw | 16 | motor brackets to base plate, from below (16) |
| M3 x 8 button head screw | 2 | cradle top clamp (2) |
| M3 x 8 grub (set) screw | 12 | motor clamp, two per bracket (8); wheel hub onto the shaft flat (4) |
| M3 x 10 thread-forming screw for plastic | 2 | Pi carrier lock, one through each guide (2) |
| M3 x 12 nylon screw | 2 | magnetometer and spacer to top deck (2) |
| M3 hex nut | 8 | under the tray, on the Pi guide screws (4); captive in each wheel hub (4) |
| M3 heat-set insert, 5.7 mm long | 37 | deck posts (8); tray standoffs (12); motor brackets (8); side shear panels (4); rear control panel (2); electronics tray (1); camera cradle (2) |
| M3 heat-set insert, 4.0 mm long | 45 | base plate (20); fenders a (4); fenders b (4); side shear panels (4); rear control panel (2); top deck (11) |
| M2.5 x 10 pan head screw | 4 | A1M8 feet to riser, from below (4) |
| M2.5 x 6 pan head screw | 4 | Raspberry Pi to carrier, from below (4) |
| M2.5 hex nut | 4 | on top of the Raspberry Pi board (4) |
| M2 x 6 self-tapping screw | 6 | servo tabs to drive cheek (2); servo horn to cradle (4) |

Use brass or nylon for the two steel screws nearest the magnetometer: the rear-left deck-post top screw (M3 x 10, 6 mm from the board) and the rear-panel top-left screw (M3 x 8, 12 mm).

Items marked PLACEHOLDER in `BOM.csv` are modelled as blocks with assumed sizes. Buy them, measure them, and check the parts of `print_settings.md` section 10 before printing those.

## Conventions

* **STL**: millimetres; each part lies in its recommended print orientation with the bed at Z = 0. These files are for printing, not for assembly reference.
* **STEP**: rover coordinates, origin on the ground under the chassis centre, +X forward, +Y left, +Z up. Fusion writes centimetres as the length unit of the file; every STEP reader applies it, and the model opens at true size (263 x 218 x 210 mm). Re-imported into Fusion: 422 of 422 solids at their position, largest volume difference 0.017 %.
* **3MF**: millimetres, one mesh object per solid. It is a viewing and measuring reference. Do not print it as one job: it contains the purchased parts and all screws.
* The STEP and 3MF files contain SLAMTEC's CAD model of the RPLIDAR A1M8. Check SLAMTEC's terms before publishing them in a public repository.
* **component_dimensions.csv**: `size_*` is the part as modelled, in rover axes; `print_*` is the part as it lies in its STL file; `assembly_*` is where the first instance sits in the assembly; `holes_and_bores` lists round holes as count x diameter x depth with their axis in rover axes, then partial arcs such as slot ends.

## Order of work

1. Buy the placeholder items and measure them; update the CAD if they differ.
2. Print the parts that are safe now, then the rest.
3. Press in the 82 inserts (`print_settings.md`, section 9).
4. Assemble with `assembly_guide.pdf`.

## Checks made on this package

| Check | Result |
|---|---|
| Every intended printable body has an STL | 30 bodies, 30 files, 50 pieces; no purchased part and no fastener among them |
| STL units and size | millimetres; largest size difference to the CAD body 0.0000 mm; largest volume difference 0.0051 % |
| STL integrity | 30 of 30 closed with no open edge; 28 of 30 fully manifold; 2 carry knife-edge lines that exist in the CAD (print_settings.md, section 11) |
| STEP opens | re-imported into a new Fusion document: 422 solids, all at their position, overall 263 x 218 x 210 mm |
| STEP structure | 81 components, 114 occurrences and 379 distinct solids written; Fusion's own re-import drops the 3 components that have no geometry and renames bodies Body1, Body2, ... |
| 3MF | unit millimeter, 422 mesh objects, 1 074 002 triangles, overall 263 x 218 x 210 mm |

Not done: slicing, printing, and any fit check on real hardware.
