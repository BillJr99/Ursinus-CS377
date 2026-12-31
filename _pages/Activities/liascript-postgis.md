<!--
author:   William Mongan
language: en
narrator: US English Male

comment: Render with https://www.billmongan.com/LiaScript/?https://raw.githubusercontent.com/BillJr99/Ursinus-CS377/gh-pages/_pages/Activities/liascript-postgis.md

link:   https://cdn.jsdelivr.net/gh/BillJr99/Ursinus-Boilerplate-Assets@main/css/liascript-custom.css?v=2025-08-23-4
        https://fonts.googleapis.com/css2?family=Lexend+Deca&display=swap

-->
# Which restaurants are in our delivery zone?

Suppose we found three restaurants that serve the kind of food we like. Our courier picks up orders anywhere in a rectangular zone, including along its boundary. Which restaurants can we order from?

We'll model the restaurants, a delivery route and the zone in PostgreSQL with PostGIS. Then we'll test each location and measure the part of the route that lies in the zone.

## Sketch the map

On graph paper, let each unit represent one city block. Start at the southwest corner of the zone. Measure x to the east and y to the north.

- Draw a rectangle from (0, 0) to (6, 4). Use a **polygon** to represent the entire zone, including its interior and boundary.
- Mark a **point** for each restaurant. The cafe is at (2, 2), the deli at (6, 2) and the grill at (8, 2).
- Draw a **line** from (-1, 2) to (9, 2) for the courier's route.

**Which restaurants would you include? How many blocks does the courier travel in the zone?** You can also work this out by comparing the x coordinates.

## Store the zone and route

Run these examples in order in one PostgreSQL session with PostGIS enabled. [ST_GeomFromText](https://postgis.net/docs/ST_GeomFromText.html) converts well-known text (WKT) into a geometry. We use a local grid for all the shapes.

```sql
CREATE TEMP TABLE trip AS
SELECT ST_GeomFromText(
         'POLYGON((0 0, 6 0, 6 4, 0 4, 0 0))'
       ) AS zone,
       ST_GeomFromText('LINESTRING(-1 2, 9 2)') AS route;
```

Trace the polygon in order. Why do we visit (0, 0) twice?

<details><summary>Check your sketch</summary>

The last segment returns us to the first corner to close the ring. The route is a line string with two different endpoints.

</details>

## Test the pickup locations

```sql
WITH restaurants(name, location) AS (
  VALUES ('Cafe',  ST_GeomFromText('POINT(2 2)')),
         ('Deli',  ST_GeomFromText('POINT(6 2)')),
         ('Grill', ST_GeomFromText('POINT(8 2)'))
)
SELECT name, ST_Covers(zone, location) AS pickup,
       ST_Contains(zone, location) AS interior
FROM restaurants CROSS JOIN trip
ORDER BY name;
```

The cross join pairs each restaurant with the one row in `trip`. **Which restaurant gives different answers for the two tests?**

## Compare the results

| Restaurant | Pickup | Interior |
| --- | --- | --- |
| Cafe | true | true |
| Deli | true | false |
| Grill | false | false |

The deli sits on the eastern edge at x = 6. [ST_Covers](https://postgis.net/docs/ST_Covers.html) includes that point, so the courier can pick up there. For a point on the boundary, [ST_Contains](https://postgis.net/docs/ST_Contains.html) returns false.

**What would change if the deli moved one block west?**

<details><summary>Check your prediction</summary>

At (5, 2) both tests return true. The deli was already eligible for pickup.

</details>

## Measure the route

Both endpoints lie outside the zone. How could we find the part of the route that the courier travels inside it?

```sql
SELECT ST_Length(route) AS total_blocks,
       ST_Length(ST_Intersection(route, zone)) AS zone_blocks
FROM trip;
```

[ST_Intersection](https://postgis.net/docs/ST_Intersection.html) gives us the segment from (0, 2) to (6, 2). [ST_Length](https://postgis.net/docs/ST_Length.html) measures it in our grid units. We get 6 blocks out of the full 10.

**Try it.** Change the route to run from (-1, 5) to (9, 5). Predict both lengths, then update the temporary table and run the length query again.

```sql
UPDATE trip SET route = ST_GeomFromText('LINESTRING(-1 5, 9 5)');
```

<details><summary>Check your answer</summary>

The route still spans 10 blocks. It runs one block north of the zone, so the intersection is empty and its length is 0.

</details>
