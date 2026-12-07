# Print settings - recommendations

These are recommendations, not a tested profile. No printer, slicer or filament has been chosen for this project, nothing here has been sliced, and no part has been printed yet. The figures in the tables (sizes, overhang areas, insert counts) are measured on the exported meshes; the masses are estimates.

## 1. Before you slice

* All 30 STL files are in **millimetres** and are **already oriented for printing**: Z is up, the bed is at Z = 0 and the part is centred on the origin. Load them without re-orienting. They are not in assembly position; the assembly position of every part is in `assembly/rescue_rover_assembly.step`.
* A file name ending in `_x4`, `_x6` or `_x2` says how many copies the rover needs. 30 files, **50 pieces**.
* Mesh tolerance of the export: 0.01 mm surface deviation, 10 degree normal deviation. Sizes and volumes of the STL files match the CAD bodies (largest size difference 0.0000 mm, largest volume difference 0.0051 %).
* Holes are modelled at nominal size, with no compensation for any printer: 3.4 and 3.6 mm for M3 clearance, 4.0 mm for the heat-set inserts, 2.8 mm for M2.5 clearance and for the thread-forming screws, 1.5 and 1.6 mm pilot holes for M2 self-tapping screws.
* Print one `tray_standoff` and one `motor_bracket` first and try an insert, an M3 screw and the motor in them. That tells you whether your printer needs hole compensation before you spend filament on the plates.

### Bed size

| Part | Footprint on the bed, mm | Height, mm |
|---|---|---|
| base plate | 216 x 164 | 5.0 |
| top deck | 224 x 150 | 5.0 |
| electronics tray | 188 x 160 | 13.5 |
| battery cassette base | 177 x 131 | 12.0 |
| power bank sled | 164 x 78 | 2.5 |
| pi carrier | 128 x 81 | 10.4 |

The top deck needs **224 x 150 mm** of printable area and the base plate 216 x 164 mm. A 220 x 220 mm bed is too short for the top deck, also on the diagonal. The tallest print is the rear control panel, 100 mm.

## 2. Material

* **Structure: PETG** is what the mass estimates assume (1.27 g/cm3). It is tough, tolerates the warmth near the motors and the buck converter, and takes heat-set inserts well. PLA is fine for fit checks. ASA or ABS are alternatives if you have an enclosure.
* **Tyres: TPU, about 95A** (1.21 g/cm3 assumed). They are the only flexible parts.
* Colour is free. The CAD uses black, dark grey, silver, blue and white.

## 3. Baseline settings

| Setting | Normal parts | High-strength parts |
|---|---|---|
| Nozzle / layer height | 0.4 mm / 0.2 mm | 0.4 mm / 0.2 mm |
| Walls | 3 (1.2 mm) | 4 to 5 |
| Top and bottom | 5 layers (1.0 mm) | 5 layers or more |
| Infill | 20 % | 40 to 50 % |
| Supports | only where section 7 lists them, from the build plate only | same |
| Brim | tall or narrow parts: posts, standoffs, control panel, LiDAR riser | same |

The mass estimates in `BOM.csv` and `component_dimensions.csv` use 1.2 mm of solid skin over the whole surface plus 20 % infill inside. Denser settings for the high-strength parts add mass; solid masses are listed next to the estimates as the upper bound.

TPU: print slowly (20 to 30 mm/s), keep retraction short, and dry the filament first.

## 4. All parts

| # | File | Qty | Material | As printed X x Y x Z, mm | Orientation in the file | Supports | Est. g each |
|---|---|---|---|---|---|---|---|
| 1 | `stl/chassis/base_plate.stl` | 1 | PETG | 216 x 164 x 5.0 | Flat, underside on the bed, as it sits in the rover. | none | 137.0 |
| 2 | `stl/chassis/deck_post_x4.stl` | 4 | PETG | 11 x 11 x 72.0 | Upright, axis vertical. | none | 5.8 |
| 3 | `stl/chassis/front_bumper.stl` | 1 | PETG | 140 x 34 x 24.0 | Right way up, underside on the bed. The tongue's top face (it seats against the plate) and the sloped nose then print clean. | required | 29.2 |
| 4 | `stl/chassis/rear_bumper.stl` | 1 | PETG | 140 x 26 x 24.0 | Right way up, underside on the bed, so the tongue's seating face prints clean. | required | 30.6 |
| 5 | `stl/chassis/rear_control_panel.stl` | 1 | PETG | 72 x 23 x 100.0 | Standing on one side edge (100 mm tall on a 72 x 23 mm footprint). Both faces carry features, so lying flat would need supports across a face. | none | 36.0 |
| 6 | `stl/upper_deck/top_deck.stl` | 1 | PETG | 224 x 150 x 5.0 | Flat, underside on the bed. | none | 114.1 |
| 7 | `stl/motor_mounts/motor_bracket_x4.stl` | 4 | PETG | 48 x 24 x 32.0 | Bore axis vertical, so the 16.4 mm bore prints round. | none | 13.6 |
| 8 | `stl/wheels/wheel_rim_x4.stl` | 4 | PETG | 51 x 51 x 29.5 | Outer disc on the bed, hub pointing up. | optional | 22.0 |
| 9 | `stl/wheels/wheel_tyre_tpu_x4.stl` | 4 | TPU 95A | 65 x 65 x 22.0 | Axis vertical, one sidewall on the bed. | none | 19.4 |
| 10 | `stl/lidar_mount/lidar_riser.stl` | 1 | PETG | 104 x 28 x 86.0 | Standing on one end (86 mm tall). | none | 45.3 |
| 11 | `stl/camera_mechanism/tilt_cheek_drive.stl` | 1 | PETG | 46 x 44 x 17.0 | Lying flat, outer face on the bed, so the layers run along the cheek. | none | 7.2 |
| 12 | `stl/camera_mechanism/tilt_cheek_idle.stl` | 1 | PETG | 44 x 20 x 45.5 | Upright on its foot. | none | 9.6 |
| 13 | `stl/camera_mechanism/camera_cradle.stl` | 1 | PETG | 117 x 48 x 36.8 | Floor on the bed, open side up. | optional | 37.1 |
| 14 | `stl/camera_mechanism/camera_cradle_top_clamp.stl` | 1 | PETG | 102 x 19 x 4.0 | Flat. | none | 7.9 |
| 15 | `stl/camera_mechanism/tilt_axle_spacer.stl` | 1 | PETG | 11 x 11 x 8.5 | Flat ring, axis vertical. | none | 0.5 |
| 16 | `stl/camera_mechanism/tilt_axle_retaining_collar.stl` | 1 | PETG | 11 x 11 x 2.0 | Flat ring, axis vertical. | none | 0.1 |
| 17 | `stl/camera_mechanism/camera_cable_anchor.stl` | 1 | PETG | 21 x 11 x 12.0 | On its end face. | none | 1.6 |
| 18 | `stl/electronics_mounting/electronics_tray.stl` | 1 | PETG | 188 x 160 x 13.5 | Flat, underside on the bed. | none | 108.6 |
| 19 | `stl/electronics_mounting/tray_standoff_x6.stl` | 6 | PETG | 10 x 10 x 36.0 | Upright, axis vertical. | none | 2.7 |
| 20 | `stl/electronics_mounting/vero_board_front_gate.stl` | 1 | PETG | 16 x 14 x 11.0 | Upside-down, top face on the bed. | none | 1.5 |
| 21 | `stl/electronics_mounting/pi_carrier.stl` | 1 | PETG | 128 x 81 x 10.4 | Flat, underside on the bed. | none | 16.4 |
| 22 | `stl/electronics_mounting/pi_carrier_guide_port.stl` | 1 | PETG | 60 x 19 x 11.0 | On its outer side, groove facing up. | none | 6.6 |
| 23 | `stl/electronics_mounting/pi_carrier_guide_starboard.stl` | 1 | PETG | 60 x 19 x 11.0 | On its outer side, groove facing up. | none | 6.1 |
| 24 | `stl/electronics_mounting/magnetometer_spacer.stl` | 1 | PETG | 16 x 14 x 6.0 | Flat. | none | 1.4 |
| 25 | `stl/battery_compartments/battery_cassette_base.stl` | 1 | PETG | 177 x 131 x 12.0 | Flat, underside on the bed. | none | 73.8 |
| 26 | `stl/battery_compartments/lipo_sled.stl` | 1 | PETG | 164 x 43 x 2.5 | Flat, top face on the bed. | none | 21.0 |
| 27 | `stl/battery_compartments/power_bank_sled.stl` | 1 | PETG | 164 x 78 x 2.5 | Flat, top face on the bed. | none | 38.0 |
| 28 | `stl/brackets_and_supports/side_shear_panel_x2.stl` | 2 | PETG | 76 x 56 x 19.0 | Outer face on the bed. | none | 18.9 |
| 29 | `stl/brackets_and_supports/wheel_fender_a_x2.stl` | 2 | PETG | 78 x 26 x 39.0 | On its outboard edge, arc standing as a wall. | required | 10.4 |
| 30 | `stl/brackets_and_supports/wheel_fender_b_x2.stl` | 2 | PETG | 78 x 26 x 39.0 | On its outboard edge, arc standing as a wall. | required | 10.4 |

![Print orientations](images/print_orientations.png)

## 5. Parts that need high strength

| # | Part | Why | Kind |
|---|---|---|---|
| 1 | base plate | Main structural plate. Posts, standoffs, motor brackets, bumpers, fenders and panels all bolt to it. | load-bearing |
| 2 | deck post | Four posts that carry the top deck, 72 mm long. | load-bearing |
| 3 | front bumper | Front bumper and headlight carrier. Its tongue is screwed under the base plate. | impact |
| 4 | rear bumper | Rear bumper and tail-light carrier. Its tongue is screwed under the base plate. | impact |
| 6 | top deck | Upper deck. Carries the LiDAR riser, the camera tilt head and the magnetometer, and ties the four posts and three panels together. | load-bearing |
| 7 | motor bracket | Clamps one gearmotor by its gearbox and hangs it under the base plate. Four identical. | load-bearing |
| 8 | wheel rim | One-piece wheel: hub, disc and tyre seat. Driven directly by the gearmotor's D-shaft. | load-bearing |
| 10 | lidar riser | Raises the RPLIDAR A1M8 28 mm above the deck so its scan plane clears the camera head. | load-bearing |
| 11 | tilt cheek drive | Drive-side cheek of the camera tilt head; holds the MG90S servo by its two tabs. | load-bearing |
| 12 | tilt cheek idle | Idle-side cheek of the camera tilt head; holds the 608ZZ bearing. | load-bearing |
| 19 | tray standoff | Six standoffs that carry the electronics tray, 36 mm long. | load-bearing |
| 28 | side shear panel | Side panel between base plate and deck; stops the deck posts racking. Carries two marker LEDs. | load-bearing |

Use the high-strength column of section 3 for the load-bearing parts. For the two bumpers toughness matters more than stiffness: PETG with 3 to 4 walls is enough.

## 6. Parts that need dimensional accuracy

| # | Part | What has to be right |
|---|---|---|
| 1 | base plate | Hole pattern (24 screw holes, 20 insert pockets) and flatness. |
| 2 | deck post | Length 72.0 mm sets the deck height; both ends must be square. All four the same length. |
| 3 | front bumper | Tongue thickness 5.0 mm and its two screw holes. |
| 4 | rear bumper | Tongue thickness 5.0 mm and its two screw holes. |
| 5 | rear control panel | Hole diameters 22.5, 16.2, 12.2 (x2) and 5.2 mm: they must match the parts you buy. |
| 6 | top deck | Hole pattern (10 screw holes, 11 insert holes) and flatness: the LiDAR scan plane is only as flat as this deck. |
| 7 | motor bracket | Bore 16.4 mm on a 16 mm gearbox; flange slots for M3. |
| 8 | wheel rim | D-bore 3.1 mm with a flat; tyre seat 48 mm; runs true only if the bore is square to the disc. |
| 9 | wheel tyre tpu | Inner diameter 48 mm on the rim seat. |
| 10 | lidar riser | Four 2.8 mm holes on the A1M8 foot pattern (from SLAMTEC's CAD model); top face flat and parallel to the feet, because the scan plane tilts with it. |
| 11 | tilt cheek drive | Servo opening for an MG90S and the two 1.6 mm pilot holes for its tab screws. |
| 12 | tilt cheek idle | Bearing seat 22.0 mm x 7 mm: a press fit for a 608ZZ. |
| 13 | camera cradle | Webcam pocket, 8.0 mm pin socket, 21 mm horn register, four 1.5 mm pilot holes on the horn circle. |
| 14 | camera cradle top clamp | Hole spacing matches the cradle. |
| 15 | tilt axle spacer | Length 8.5 mm; bore 8.2 mm slides on the pin. |
| 16 | tilt axle retaining collar | Bore 8.2 mm: a sliding fit, so it does not hold itself. |
| 18 | electronics tray | Rail gap for a 100 mm wide, 1.6 mm thick board; six standoff holes. |
| 19 | tray standoff | Length 36.0 mm; all six the same. |
| 21 | pi carrier | Pi hole pattern 58 x 49 mm (official drawing); edge thickness for the guide grooves; two 2.8 mm side holes for the lock screws. |
| 22 | pi carrier guide port | Groove height against the carrier edge: it should slide without rattling. |
| 23 | pi carrier guide starboard | Groove height against the carrier edge: it should slide without rattling. |
| 24 | magnetometer spacer | Two 3.4 mm holes at 8 mm pitch. |
| 25 | battery cassette base | Lane widths against the two sleds. |
| 26 | lipo sled | Width against its cassette lane. |
| 27 | power bank sled | Width against its cassette lane. |
| 28 | side shear panel | Height between its feet and its top flange (72 mm, same as the posts). |
| 29 | wheel fender a | Two insert holes in the foot. |
| 30 | wheel fender b | Two insert holes in the foot. |

## 7. Parts that need supports

| # | Part | Supports | Where |
|---|---|---|---|
| 3 | front bumper | required | Under the 80 x 12 mm tongue, 14 mm above the bed. The cable channel roof is a 13 mm bridge and needs none. Printing upside-down halves the support height but puts it on the tongue's seating face and on the nose. |
| 4 | rear bumper | required | Under the 132 x 12 mm tongue, 14 mm above the bed. The cable channel roof is an 8 mm bridge and needs none. |
| 8 | wheel rim | optional | A 1.5 mm lip runs round the top at 23.5 mm; it normally prints without support. |
| 13 | camera cradle | optional | Two 7 x 26 mm ledges sit 2.5 mm above the bed; a few support lines or a slow bridge. |
| 29 | wheel fender a | required | A ribbon under the inner flange, 23.5 mm above the bed (about 24 x 73 mm), and under the mounting block. |
| 30 | wheel fender b | required | A ribbon under the inner flange, 23.5 mm above the bed (about 24 x 73 mm), and under the mounting block. |

Every other part prints without supports in the orientation of its file. Their largest unsupported features are short bridges, listed here so nothing surprises you:

| # | Part | Note |
|---|---|---|
| 1 | base plate | The 16 blind insert pockets open towards the bed; their thin roofs bridge 4 mm. |
| 5 | rear control panel | The round holes print as vertical circles; the 22.5 mm hole may need a light clean-up. |
| 7 | motor bracket | The two insert holes are horizontal in this orientation and come out slightly oval. |
| 9 | wheel tyre tpu | The tread lugs overhang by a few millimetres only. |
| 10 | lidar riser | Only short bridges of 13 mm or less. |
| 11 | tilt cheek drive | Two 4 x 8 mm bridges 4.5 mm above the bed. |
| 12 | tilt cheek idle | The top of the 22 mm bearing seat bridges on its own. |
| 18 | electronics tray | The rail lips overhang 2 mm; four 8 x 22 mm recesses bridge 8 mm, 2.2 mm above the bed. |
| 21 | pi carrier | Four screw-head counterbores open towards the bed. |
| 25 | battery cassette base | Four shallow recesses, up to 10 mm wide, bridge 1 to 2 mm above the bed. |

## 8. What to print separately

| # | Part | Plate grouping |
|---|---|---|
| 1 | base plate | Fills the bed: print alone. |
| 2 | deck post | Print the four together with a brim; slender and 72 mm tall. |
| 3 | front bumper | Can share a plate with the rear bumper. |
| 4 | rear bumper | Can share a plate with the front bumper. |
| 5 | rear control panel | Tall and narrow: print alone or well apart from other parts. |
| 6 | top deck | Fills the bed: print alone. Needs 224 x 150 mm, the largest footprint in the set. |
| 7 | motor bracket | Print the four together. |
| 8 | wheel rim | Print the four together. |
| 9 | wheel tyre tpu | Different material: its own print job. |
| 10 | lidar riser | Tall: print alone or with other tall parts. |
| 11 | tilt cheek drive | Small: print with the other camera parts. |
| 12 | tilt cheek idle | Small: print with the other camera parts. |
| 13 | camera cradle | Print with the top clamp once the webcam is known. |
| 14 | camera cradle top clamp | Print with the cradle. |
| 15 | tilt axle spacer | Small parts plate. |
| 16 | tilt axle retaining collar | Small parts plate. |
| 17 | camera cable anchor | Small parts plate. |
| 18 | electronics tray | Fills most of the bed: print alone. |
| 19 | tray standoff | Print the six together with a brim. |
| 20 | vero board front gate | Small parts plate. |
| 22 | pi carrier guide port | Print the two guides together. |
| 23 | pi carrier guide starboard | Print the two guides together. |
| 24 | magnetometer spacer | Small parts plate. |
| 26 | lipo sled | Print the two sleds together. |
| 27 | power bank sled | Print the two sleds together. |
| 28 | side shear panel | Print the two together. |
| 29 | wheel fender a | Print both pairs of fenders together. |
| 30 | wheel fender b | Print both pairs of fenders together. |

## 9. Threaded inserts and post-processing

82 M3 heat-set inserts go into 4.0 mm printed holes: **37 of 5.7 mm length and 45 of 4.0 mm length**. Buy inserts that are specified for a 4.0 mm hole and check the maker's hole size before you print; the CAD hole is 4.0 mm everywhere.

| # | Part | Parts | Inserts per part | Inserts in total |
|---|---|---|---|---|
| 1 | base plate | 1 | 20 x 4.0 mm from the underside | 20 |
| 2 | deck post | 4 | 1 x 5.7 mm from the top face; 1 x 5.7 mm from the underside | 8 |
| 5 | rear control panel | 1 | 2 x 4.0 mm from the top face; 2 x 5.7 mm from the underside | 4 |
| 6 | top deck | 1 | 11 x 4.0 mm from the top face | 11 |
| 7 | motor bracket | 4 | 1 x 5.7 mm from the front face; 1 x 5.7 mm from the rear face | 8 |
| 13 | camera cradle | 1 | 2 x 5.7 mm from the top face | 2 |
| 18 | electronics tray | 1 | 1 x 5.7 mm from the front face | 1 |
| 19 | tray standoff | 6 | 1 x 5.7 mm from the top face; 1 x 5.7 mm from the underside | 12 |
| 28 | side shear panel | 2 | 2 x 4.0 mm from the top face; 2 x 5.7 mm from the underside | 8 |
| 29 | wheel fender a | 2 | 2 x 4.0 mm from the underside | 4 |
| 30 | wheel fender b | 2 | 2 x 4.0 mm from the underside | 4 |

Method: soldering iron with an insert tip at about the printing temperature of the filament; press straight, stop when the insert is flush, then press the face against something flat and cold while the plastic is still soft. Do the inserts before any assembly.

Other post-processing:

| # | Part | Do this |
|---|---|---|
| 1 | base plate | Check every clearance hole with an M3 screw; clear stringing with a 3.5 mm drill by hand. |
| 2 | deck post | Inserts in both ends: let the first cool before turning the post over. |
| 3 | front bumper | Remove the support from under the tongue. Headlight holes are 10.2 mm for 10 mm LEDs. |
| 4 | rear bumper | Remove the support from under the tongue. Tail-light holes are 10.2 mm for 10 mm LEDs. |
| 5 | rear control panel | Brim recommended; trim it afterwards. Fit the controls before the panel goes on the rover. |
| 6 | top deck | 11 inserts from the top face; the holes are through holes, so press against a flat surface. |
| 7 | motor bracket | Two inserts per bracket, one from each side, into the horizontal holes: open them with the soldering tip or a 4 mm drill if they printed tight. |
| 8 | wheel rim | Press an M3 nut into the hub pocket. Try the bore on the motor shaft before fitting the tyre. |
| 9 | wheel tyre tpu | Flexible filament: print slowly and dry the filament first. No adhesive is specified in the design; the tyre is held by its fit on the rim. |
| 10 | lidar riser | Brim recommended. Fit the A1M8 to the riser before the riser goes on the deck. |
| 11 | tilt cheek drive | The M2 self-tapping screws cut their own thread: drive them once, do not over-tighten. |
| 12 | tilt cheek idle | Press the bearing in squarely (vice with soft jaws). Scrape the seat if the bearing will not start. |
| 13 | camera cradle | Two inserts from the top. Press or glue the 8 mm pin into its socket. |
| 16 | tilt axle retaining collar | The design defines no retention for this collar; a drop of cyanoacrylate on the pin holds it. |
| 18 | electronics tray | One insert in the front edge (horizontal hole). Slide the bare board through the rails before soldering anything to it. |
| 19 | tray standoff | Inserts in both ends. |
| 21 | pi carrier | The M3 thread-forming lock screws cut into the 2.8 mm holes: drive them once, gently. |
| 24 | magnetometer spacer | Use the nylon screws here, not steel. |
| 28 | side shear panel | Four inserts per panel: two in the feet from below, two in the top flange from above. All four holes are horizontal as printed. |
| 29 | wheel fender a | Two inserts from below into the foot. |
| 30 | wheel fender b | Two inserts from below into the foot. |

## 10. Do not print yet

These parts fit a purchased item whose real dimensions are not in the CAD. Measure the item first; printing them now may waste the filament.

| # | Part | Reason |
|---|---|---|
| 5 | rear control panel | Hole sizes are for a short-body 22 mm E-stop, 12 mm switches, a 16 mm selector and a 5 mm LED bezel, none of which has been measured. Measure the purchased controls first. |
| 7 | motor bracket | The bore is sized for a 16 mm gearbox that has not been measured. Measure the gearmotor first; the bore follows the `mot_gb_d` parameter in the Fusion design. |
| 8 | wheel rim | The bore is cut for a 3 mm shaft with a flat at 2.5 mm, 10 mm long, none of it measured. This bore does not follow the Fusion parameters: it has to be re-cut in CAD if the shaft differs. |
| 11 | tilt cheek drive | Print after the webcam check: the tilt head was laid out around the placeholder webcam. |
| 12 | tilt cheek idle | Print after the webcam check: the tilt head was laid out around the placeholder webcam. |
| 13 | camera cradle | HOLD. The pocket fits a 35 x 95 x 30 mm placeholder, not a measured webcam. The first brief names a FIFINE K420, whose maker publishes about 75 x 53 x 49 mm: that camera does not fit this pocket. The part has no feature history in Fusion and must be re-modelled for the real camera. |
| 14 | camera cradle top clamp | HOLD with the cradle: sized for the placeholder webcam. |
| 18 | electronics tray | Measure the Vero board first: width and thickness were taken as 100 mm and 1.6 mm. |
| 24 | magnetometer spacer | The 8 mm hole pitch is a placeholder: measure the magnetometer board. The two matching inserts in the top deck depend on the same number. |
| 25 | battery cassette base | Lane sizes follow the placeholder batteries (LiPo 120 x 36 x 28, power bank 146 x 68 x 25 mm). |
| 26 | lipo sled | Sized for a 120 x 36 x 28 mm placeholder pack. Measure the LiPo first. |
| 27 | power bank sled | Sized for a 146 x 68 x 25 mm placeholder. Measure the power bank first. |

Safe to print now (18 files): base plate, deck post, front bumper, rear bumper, top deck, wheel tyre tpu, lidar riser, tilt axle spacer, tilt axle retaining collar, camera cable anchor, tray standoff, vero board front gate, pi carrier, pi carrier guide port, pi carrier guide starboard, side shear panel, wheel fender a, wheel fender b.

## 11. Mesh notes

All 30 meshes are closed (no open edges) and have the volume of their CAD body. Two of them contain knife-edge lines that come from the CAD geometry, where a hole touches a face along a line of zero thickness. The meshes were not repaired, because that would change the approved geometry:

| Part | Lines | Where | Effect |
|---|---|---|---|
| front bumper | 2 | the two 8 mm cable holes in the tongue touch its rear end face along 5 mm | the wall is paper-thin or open along that line; no function affected |
| camera cradle | 1 | the 6 mm horn-hub hole on the servo side touches the ledge above it along 3 mm | none expected; the cradle is to be re-modelled for the real webcam anyway |

Slicers normally accept such meshes; if yours reports a non-manifold edge on these two files, that is the cause. Not checked in a slicer: none is installed on the export PC.

## 12. Filament estimate

| Material | Pieces | Estimate, g | Solid upper bound, g |
|---|---|---|---|
| PETG | 46 | 990 | 1325 |
| TPU | 4 | 78 | 125 |

Supports, brims and failed prints are not included.
