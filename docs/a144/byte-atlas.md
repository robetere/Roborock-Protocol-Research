# a144 RRMap visual atlas

All 59 parser block identifiers, plus common framing. Offsets are relative to the payload/record, not file start. Diagram field boxes are schematic and labelled with actual widths. Variable layouts and unread bytes are explicitly marked; they are not permission to read beyond a record. Original diagrams, not Roborock artwork. Refer to [machine-readable layouts](../../catalogues/a144-byte-layouts-v0.3.json). Physical units and integer signedness may require further validation. The map and photo payloads remain private.

## Common prefix

![Common prefix](../../diagrams/a144/prefix.svg)

Header length includes the prefix. RR header extends with major/minor/index/sequence. Extra block headers often contain a four-byte count; see prior catalogue and parser references. Path blocks have num/size/angle; patrol headers have taskId and sometimes count.

## Index

[1 charger](#block-1-charger) · [2 map](#block-2-map) · [3 path](#block-3-path) · [4 pathGoto](#block-4-pathgoto) · [5 pathGotoPlan](#block-5-pathgotoplan) · [6 zones](#block-6-zones) · [7 target](#block-7-target) · [8 robot](#block-8-robot) · [9 fbzs](#block-9-fbzs) · [10 walls](#block-10-walls) · [11 blocks](#block-11-blocks) · [12 mfbzs](#block-12-mfbzs) · [13 obstaclesOld](#block-13-obstaclesold) · [14 ignoredObstaclesOld](#block-14-ignoredobstaclesold) · [15 obstacles](#block-15-obstacles) · [16 ignoredObstacles](#block-16-ignoredobstacles) · [17 carpetMap](#block-17-carpetmap) · [18 mopPath](#block-18-moppath) · [19 cfbzs](#block-19-cfbzs) · [20 pathType](#block-20-pathtype) · [21 smartZones](#block-21-smartzones) · [22 customCarpet](#block-22-customcarpet) · [23 clfbzs](#block-23-clfbzs) · [24 floorMap](#block-24-floormap) · [25 furnitures](#block-25-furnitures) · [26 dockType](#block-26-docktype) · [27 enemies](#block-27-enemies) · [28 dsfbz](#block-28-dsfbz) · [29 stuckpts](#block-29-stuckpts) · [30 clffbz](#block-30-clffbz) · [31 smartds](#block-31-smartds) · [32 flDirec](#block-32-fldirec) · [33 date](#block-33-date) · [34 nonceData](#block-34-noncedata) · [36 extZones](#block-36-extzones) · [37 patrol](#block-37-patrol) · [38 petPatrol](#block-38-petpatrol) · [39 modeCarpet](#block-39-modecarpet) · [41 stroyPt](#block-41-stroypt) · [42 dirtyRect](#block-42-dirtyrect) · [43 ignoreDirtyRect](#block-43-ignoredirtyrect) · [44 brushPt](#block-44-brushpt) · [45 dirtyNew](#block-45-dirtynew) · [46 mopErrPt](#block-46-moperrpt) · [47 eraserZone](#block-47-eraserzone) · [48 longCarpet](#block-48-longcarpet) · [49 dsSides](#block-49-dssides) · [50 steeringPt](#block-50-steeringpt) · [51 sensorInfo](#block-51-sensorinfo) · [52 lowSpaces](#block-52-lowspaces) · [53 tidyZones](#block-53-tidyzones) · [54 garbage](#block-54-garbage) · [55 zoneLines](#block-55-zonelines) · [57 pathArg](#block-57-patharg) · [58 objPatrol](#block-58-objpatrol) · [59 curtain](#block-59-curtain) · [60 missZone](#block-60-misszone) · [99 dsTypeHeight](#block-99-dstypeheight) · [1024 digest](#block-1024-digest)

## Block 1 charger

Single pose. Parser schema line 4902 (source hash in catalogue).

![Block 1 byte layout](../../diagrams/a144/block-1.svg)

## Block 2 map

Raw map payload; extra header blockNum/top/left/height/width each 4 bytes. Parser schema line 4915 (source hash in catalogue).

![Block 2 byte layout](../../diagrams/a144/block-2.svg)

## Block 3 path

Record stride from header; num/size/angle each 4 bytes. Parser schema line 4922 (source hash in catalogue).

![Block 3 byte layout](../../diagrams/a144/block-3.svg)

## Block 4 pathGoto

Same as block 3. Parser schema line 4937 (source hash in catalogue).

![Block 4 byte layout](../../diagrams/a144/block-4.svg)

## Block 5 pathGotoPlan

Same as block 3. Parser schema line 4952 (source hash in catalogue).

![Block 5 byte layout](../../diagrams/a144/block-5.svg)

## Block 6 zones

8-byte record. Parser schema line 4967 (source hash in catalogue).

![Block 6 byte layout](../../diagrams/a144/block-6.svg)

## Block 7 target

Single coordinate pair. Parser schema line 4979 (source hash in catalogue).

![Block 7 byte layout](../../diagrams/a144/block-7.svg)

## Block 8 robot

Single pose. Parser schema line 4991 (source hash in catalogue).

![Block 8 byte layout](../../diagrams/a144/block-8.svg)

## Block 9 fbzs

16-byte record. Parser schema line 5004 (source hash in catalogue).

![Block 9 byte layout](../../diagrams/a144/block-9.svg)

## Block 10 walls

8-byte record. Parser schema line 5015 (source hash in catalogue).

![Block 10 byte layout](../../diagrams/a144/block-10.svg)

## Block 11 blocks

One byte per entry. Parser schema line 5030 (source hash in catalogue).

![Block 11 byte layout](../../diagrams/a144/block-11.svg)

## Block 12 mfbzs

16-byte record. Parser schema line 5041 (source hash in catalogue).

![Block 12 byte layout](../../diagrams/a144/block-12.svg)

## Block 13 obstaclesOld

5-byte record. Parser schema line 5052 (source hash in catalogue).

![Block 13 byte layout](../../diagrams/a144/block-13.svg)

## Block 14 ignoredObstaclesOld

5-byte record. Parser schema line 5063 (source hash in catalogue).

![Block 14 byte layout](../../diagrams/a144/block-14.svg)

## Block 15 obstacles

16-byte variant or >=28 bytes; optional fields at 28 and 32. Parser schema line 5074 (source hash in catalogue).

![Block 15 byte layout](../../diagrams/a144/block-15.svg)

## Block 16 ignoredObstacles

6-byte record; final byte not read. Parser schema line 5108 (source hash in catalogue).

![Block 16 byte layout](../../diagrams/a144/block-16.svg)

## Block 17 carpetMap

Raw byte array. Parser schema line 5120 (source hash in catalogue).

![Block 17 byte layout](../../diagrams/a144/block-17.svg)

## Block 18 mopPath

Byte array. Parser schema line 5134 (source hash in catalogue).

![Block 18 byte layout](../../diagrams/a144/block-18.svg)

## Block 19 cfbzs

16-byte record. Parser schema line 5145 (source hash in catalogue).

![Block 19 byte layout](../../diagrams/a144/block-19.svg)

## Block 20 pathType

First byte only. Parser schema line 5156 (source hash in catalogue).

![Block 20 byte layout](../../diagrams/a144/block-20.svg)

## Block 21 smartZones

18-byte record. Parser schema line 5163 (source hash in catalogue).

![Block 21 byte layout](../../diagrams/a144/block-21.svg)

## Block 22 customCarpet

16-byte record. Parser schema line 5177 (source hash in catalogue).

![Block 22 byte layout](../../diagrams/a144/block-22.svg)

## Block 23 clfbzs

16-byte record. Parser schema line 5188 (source hash in catalogue).

![Block 23 byte layout](../../diagrams/a144/block-23.svg)

## Block 24 floorMap

Per-room byte array. Parser schema line 5199 (source hash in catalogue).

![Block 24 byte layout](../../diagrams/a144/block-24.svg)

## Block 25 furnitures

23-byte record. Parser schema line 5210 (source hash in catalogue).

![Block 25 byte layout](../../diagrams/a144/block-25.svg)

## Block 26 dockType

Whole payload integer; width not fixed. Parser schema line 5236 (source hash in catalogue).

![Block 26 byte layout](../../diagrams/a144/block-26.svg)

## Block 27 enemies

6-byte record. Parser schema line 5243 (source hash in catalogue).

![Block 27 byte layout](../../diagrams/a144/block-27.svg)

## Block 28 dsfbz

16-byte record. Parser schema line 5258 (source hash in catalogue).

![Block 28 byte layout](../../diagrams/a144/block-28.svg)

## Block 29 stuckpts

6-byte record. Parser schema line 5269 (source hash in catalogue).

![Block 29 byte layout](../../diagrams/a144/block-29.svg)

## Block 30 clffbz

16-byte record. Parser schema line 5284 (source hash in catalogue).

![Block 30 byte layout](../../diagrams/a144/block-30.svg)

## Block 31 smartds

16-byte record. Parser schema line 5299 (source hash in catalogue).

![Block 31 byte layout](../../diagrams/a144/block-31.svg)

## Block 32 flDirec

3-byte record. Parser schema line 5314 (source hash in catalogue).

![Block 32 byte layout](../../diagrams/a144/block-32.svg)

## Block 33 date

Whole payload integer; width not fixed. Parser schema line 5328 (source hash in catalogue).

![Block 33 byte layout](../../diagrams/a144/block-33.svg)

## Block 34 nonceData

5-byte record. Parser schema line 5335 (source hash in catalogue).

![Block 34 byte layout](../../diagrams/a144/block-34.svg)

## Block 36 extZones

16-byte record. Parser schema line 5349 (source hash in catalogue).

![Block 36 byte layout](../../diagrams/a144/block-36.svg)

## Block 37 patrol

278-byte record; header taskId (4), num (1). Parser schema line 5364 (source hash in catalogue).

![Block 37 byte layout](../../diagrams/a144/block-37.svg)

## Block 38 petPatrol

Single 262-byte prefix; header taskId (4). Parser schema line 5383 (source hash in catalogue).

![Block 38 byte layout](../../diagrams/a144/block-38.svg)

## Block 39 modeCarpet

Non-interleaved arrays: N sets of corners followed by N mode values. Parser schema line 5400 (source hash in catalogue).

![Block 39 byte layout](../../diagrams/a144/block-39.svg)

## Block 41 stroyPt

8-byte record. Parser schema line 5416 (source hash in catalogue).

![Block 41 byte layout](../../diagrams/a144/block-41.svg)

## Block 42 dirtyRect

18-byte record. Parser schema line 5433 (source hash in catalogue).

![Block 42 byte layout](../../diagrams/a144/block-42.svg)

## Block 43 ignoreDirtyRect

18-byte record. Parser schema line 5447 (source hash in catalogue).

![Block 43 byte layout](../../diagrams/a144/block-43.svg)

## Block 44 brushPt

4-byte record. Parser schema line 5461 (source hash in catalogue).

![Block 44 byte layout](../../diagrams/a144/block-44.svg)

## Block 45 dirtyNew

Derived stride; 34-byte prefix, optional status. Parser schema line 5476 (source hash in catalogue).

![Block 45 byte layout](../../diagrams/a144/block-45.svg)

## Block 46 mopErrPt

6-byte record. Parser schema line 5495 (source hash in catalogue).

![Block 46 byte layout](../../diagrams/a144/block-46.svg)

## Block 47 eraserZone

Derived stride; 20-byte prefix. Parser schema line 5514 (source hash in catalogue).

![Block 47 byte layout](../../diagrams/a144/block-47.svg)

## Block 48 longCarpet

Derived stride; 12-byte prefix. Parser schema line 5528 (source hash in catalogue).

![Block 48 byte layout](../../diagrams/a144/block-48.svg)

## Block 49 dsSides

Derived stride; variants with 4, 6, or at least 24 bytes read. Parser schema line 5545 (source hash in catalogue).

![Block 49 byte layout](../../diagrams/a144/block-49.svg)

## Block 50 steeringPt

Derived stride; first five bytes. Parser schema line 5568 (source hash in catalogue).

![Block 50 byte layout](../../diagrams/a144/block-50.svg)

## Block 51 sensorInfo

Derived stride; first six bytes. Parser schema line 5586 (source hash in catalogue).

![Block 51 byte layout](../../diagrams/a144/block-51.svg)

## Block 52 lowSpaces

Derived stride; 20-byte prefix. Parser schema line 5606 (source hash in catalogue).

![Block 52 byte layout](../../diagrams/a144/block-52.svg)

## Block 53 tidyZones

Derived stride; 20-byte prefix. Parser schema line 5621 (source hash in catalogue).

![Block 53 byte layout](../../diagrams/a144/block-53.svg)

## Block 54 garbage

Derived stride; variable tag. Parser schema line 5638 (source hash in catalogue).

![Block 54 byte layout](../../diagrams/a144/block-54.svg)

## Block 55 zoneLines

Region header then point records; point type consumes remaining stride. Parser schema line 5664 (source hash in catalogue).

![Block 55 byte layout](../../diagrams/a144/block-55.svg)

## Block 57 pathArg

Derived stride; first 4 bytes. Parser schema line 5691 (source hash in catalogue).

![Block 57 byte layout](../../diagrams/a144/block-57.svg)

## Block 58 objPatrol

Single 262-byte prefix; header taskId (4). Parser schema line 5704 (source hash in catalogue).

![Block 58 byte layout](../../diagrams/a144/block-58.svg)

## Block 59 curtain

Derived stride; 20-byte prefix. Parser schema line 5721 (source hash in catalogue).

![Block 59 byte layout](../../diagrams/a144/block-59.svg)

## Block 60 missZone

Derived stride; first 29 bytes, optional mopPower at 30. Parser schema line 5737 (source hash in catalogue).

![Block 60 byte layout](../../diagrams/a144/block-60.svg)

## Block 99 dsTypeHeight

Derived stride; first 22 bytes. Parser schema line 5771 (source hash in catalogue).

![Block 99 byte layout](../../diagrams/a144/block-99.svg)

## Block 1024 digest

Schema has no payload decoder. Parser schema line 5026 (source hash in catalogue).

![Block 1024 byte layout](../../diagrams/a144/block-1024.svg)

