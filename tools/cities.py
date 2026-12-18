"""Content for the city landing pages. One entry per city.

Every claim here is general and verifiable (county, the kinds of properties
found there, well-known areas). No invented projects, reviews or figures.
"""

CITIES = [
    {
        "slug": "west-palm-beach",
        "name": "West Palm Beach",
        "county": "Palm Beach County",
        "intro": (
            "West Palm Beach is our home base. Our office is on Georgia Avenue, "
            "so West Palm Beach homes and businesses get the shortest wait for a survey, an install "
            "or a service call. We design, install and monitor security camera systems across the city, "
            "from downtown storefronts and offices to waterfront homes and gated communities."
        ),
        "properties": [
            ("Downtown businesses", "Restaurants, bars and retail around Clematis Street and Rosemary Avenue that need clear coverage of entrances, registers and back doors."),
            ("Offices and medical suites", "Multi-tenant buildings that need lobby cameras, door access and a record of who entered after hours."),
            ("Auto and marine businesses", "Dealerships, body shops and marine service yards along the city's commercial corridors, where vehicles and equipment sit outside overnight."),
            ("Homes and condos", "Single-family homes in neighborhoods like El Cid, Flamingo Park and the South End, plus condo buildings along Flagler Drive."),
            ("HOAs and gated communities", "Gate and amenity access control paired with license plate cameras at the entrance."),
        ],
        "local": (
            "Because we are based here, we can usually get to a West Palm Beach property faster than "
            "anyone coming up from Broward or down from the Treasure Coast. That matters most when a "
            "recorder fails or a camera goes dark and you need it back before something happens."
        ),
        "faq": [
            ("Do you offer same-day service in West Palm Beach?",
             "West Palm Beach is closest to our office, so it is where we can most often schedule surveys and service calls quickly. Call (561) 693-2624 and we will give you the earliest time available."),
            ("Can you visit our location before quoting?",
             "Yes. We do a free on-site survey for every new system so the quote matches your building, your wiring and what you actually need to see."),
        ],
        "nearby": ["palm-beach-gardens", "wellington", "boynton-beach"],
    },
    {
        "slug": "boca-raton",
        "name": "Boca Raton",
        "county": "Palm Beach County",
        "intro": (
            "Boca Raton has a mix of corporate offices, busy retail and restaurants, and large gated "
            "country club communities. Each needs something different from a camera system, and all of "
            "them need it to keep working. Security Systems & More installs and monitors cameras and "
            "access control throughout Boca Raton, at the southern end of Palm Beach County."
        ),
        "properties": [
            ("Corporate and professional offices", "Office parks and buildings along the I-95 and Yamato Road corridor that need lobby, parking and door coverage plus access control by tenant."),
            ("Retail and restaurants", "Shopping centers and restaurants around Mizner Park, Glades Road and Federal Highway, where cameras over registers and entrances help with theft and disputes."),
            ("Country club and gated communities", "Gatehouse cameras, license plate recognition at entrances, and access control for clubhouses, pools and fitness rooms."),
            ("Medical and dental practices", "Cameras for waiting rooms, entrances and back-of-house areas, with controlled access to records and supply rooms."),
            ("Luxury homes", "Discreet, high-resolution coverage for estates and waterfront homes, viewable from your phone."),
        ],
        "local": (
            "Many Boca Raton communities already have camera and gate systems that were installed years "
            "ago by a developer or a past vendor. We can survey what is there, tell you honestly what is "
            "still working, and take over service and monitoring without replacing everything."
        ),
        "faq": [
            ("Do you work with Boca Raton HOAs and property managers?",
             "Yes. We work with boards and property management companies on gate access, clubhouse and pool access, and camera coverage, and we can provide entry reports for board meetings."),
            ("Can you take over a system another company installed?",
             "In most cases, yes. We will survey the existing cameras and recorder, tell you what can stay, and add 24/7 health monitoring so you know if anything goes offline."),
        ],
        "nearby": ["delray-beach", "boynton-beach", "fort-lauderdale"],
    },
    {
        "slug": "delray-beach",
        "name": "Delray Beach",
        "county": "Palm Beach County",
        "intro": (
            "Delray Beach runs from a busy downtown along Atlantic Avenue out to large residential and "
            "55+ communities west of I-95. Security Systems & More designs, installs and monitors camera "
            "systems and access control for Delray Beach restaurants, shops, offices, HOAs and homes."
        ),
        "properties": [
            ("Restaurants and nightlife", "Atlantic Avenue and Pineapple Grove restaurants and bars that need coverage of dining rooms, bars, registers, alleys and back doors, with footage you can pull quickly after an incident."),
            ("Retail shops and galleries", "Small storefronts where a few well-placed cameras and a reliable recorder make the difference after a break-in or theft."),
            ("55+ and HOA communities", "Gatehouse cameras, license plate cameras and access control for clubhouses and amenities in the large communities west of town."),
            ("Offices and medical buildings", "Door access, lobby cameras and after-hours monitoring for professional buildings."),
            ("Homes", "Coastal and in-town homes that need weather-rated outdoor cameras and phone viewing."),
        ],
        "local": (
            "Downtown Delray Beach businesses often need footage fast, whether for police, an insurance "
            "claim or a customer dispute. We set systems up so you, or we, can find and export the right "
            "clip quickly, and we monitor the system so the recording is there when you go looking for it."
        ),
        "faq": [
            ("Can you help a restaurant pull footage after an incident?",
             "Yes. We set up recorders so footage is easy to search and export, and existing clients can use our Video Request form to have us pull a clip for them."),
            ("Do you install cameras in 55+ communities?",
             "Yes. We work with community associations on gatehouse cameras, license plate recognition and access control for clubhouses and amenities."),
        ],
        "nearby": ["boca-raton", "boynton-beach", "west-palm-beach"],
    },
    {
        "slug": "boynton-beach",
        "name": "Boynton Beach",
        "county": "Palm Beach County",
        "intro": (
            "Boynton Beach is home to a large number of HOA and 55+ communities, along with marinas, "
            "shopping centers and growing commercial areas. Security Systems & More installs and monitors "
            "security cameras and access control for Boynton Beach communities, businesses and homes."
        ),
        "properties": [
            ("HOA and 55+ communities", "Gate access, visitor management, license plate cameras and clubhouse access for the many managed communities west of I-95."),
            ("Marinas and waterfront businesses", "Dock and parking coverage, and cameras that hold up to sun, salt air and storms."),
            ("Shopping centers and retail", "Coverage for storefronts, parking lots and loading areas along Congress Avenue and Boynton Beach Boulevard."),
            ("Warehouses and service businesses", "Yard, gate and loading dock cameras for businesses with vehicles and equipment on site."),
            ("Homes", "Outdoor and doorbell-area coverage with phone access for homeowners."),
        ],
        "local": (
            "In older communities, gate and camera equipment is often past its best. We can survey what "
            "you have, put together a phased plan the board can budget for, and monitor the system so "
            "the board hears about a failed camera from us, not from a resident."
        ),
        "faq": [
            ("Can you upgrade an older gate system in our community?",
             "Yes. We upgrade older gate and access systems to current keyfob, keypad or mobile credentials, and can phase the work to fit an association budget."),
            ("Do your outdoor cameras hold up near the water?",
             "We use weather-rated outdoor cameras and mounting for coastal properties, and our monitoring alerts us if a camera stops recording."),
        ],
        "nearby": ["delray-beach", "west-palm-beach", "wellington"],
    },
    {
        "slug": "wellington",
        "name": "Wellington",
        "county": "Palm Beach County",
        "intro": (
            "Wellington is known for its equestrian estates and large gated communities, and many "
            "properties here cover a lot of ground. Security Systems & More designs camera and access "
            "systems for Wellington homes, farms, communities and businesses, with coverage planned "
            "around long driveways, gates, barns and open land."
        ),
        "properties": [
            ("Equestrian estates and farms", "Gate cameras, barn and paddock coverage, and long-range or wireless links to reach outbuildings far from the house."),
            ("Gated communities and HOAs", "Entrance gates with license plate recognition, visitor management and amenity access control."),
            ("Large homes", "Perimeter, driveway and entry coverage that you can check from your phone while you are away."),
            ("Shopping centers and offices", "Parking lot, storefront and door coverage for commercial plazas along State Road 7 and Forest Hill Boulevard."),
            ("Schools, clubs and facilities", "Entry control and camera coverage for buildings with many visitors."),
        ],
        "local": (
            "Big properties are where systems most often fail quietly: a camera at the far barn drops off "
            "the network and nobody notices for months. Our 24/7 health monitoring watches every camera, "
            "so we know as soon as one goes offline."
        ),
        "faq": [
            ("Can you put cameras on a barn far from the house?",
             "Yes. Depending on the distance we use buried cable, fiber or point-to-point wireless links to bring distant buildings onto the same system."),
            ("Do you serve gated communities in Wellington?",
             "Yes. We install and service entrance gates, license plate cameras, visitor management and amenity access control for Wellington communities."),
        ],
        "nearby": ["west-palm-beach", "palm-beach-gardens", "boynton-beach"],
    },
    {
        "slug": "palm-beach-gardens",
        "name": "Palm Beach Gardens",
        "county": "Palm Beach County",
        "intro": (
            "Palm Beach Gardens combines busy office and retail corridors with gated golf communities and "
            "upscale homes. Security Systems & More designs, installs and monitors camera systems and "
            "access control for Palm Beach Gardens businesses, communities and homeowners."
        ),
        "properties": [
            ("Offices and corporate buildings", "Door access, lobby cameras and parking coverage for office buildings along PGA Boulevard and the surrounding business areas."),
            ("Retail and restaurants", "Store and restaurant coverage for entrances, registers and stockrooms."),
            ("Gated golf communities", "Gatehouse and entrance cameras, license plate recognition and clubhouse access control."),
            ("Medical practices", "Camera and access systems that protect staff, patients and supply rooms."),
            ("Homes", "Perimeter and entry coverage with phone viewing for seasonal and full-time residents."),
        ],
        "local": (
            "Many Palm Beach Gardens homeowners are away for part of the year. A system that is monitored "
            "for health, not just watched for motion, means you find out if a camera or recorder fails "
            "while you are gone, instead of when you come back."
        ),
        "faq": [
            ("Can you monitor my home while I'm away for the season?",
             "Yes. Our health monitoring alerts us if a camera goes offline, video is lost or the recorder's hard drive fails, so the system keeps recording while you are away."),
            ("Do you install access control for office buildings?",
             "Yes. We install keycard, keyfob, keypad and mobile access for offices, with schedules and entry logs by door."),
        ],
        "nearby": ["jupiter", "west-palm-beach", "wellington"],
    },
    {
        "slug": "jupiter",
        "name": "Jupiter",
        "county": "Palm Beach County",
        "intro": (
            "Jupiter sits at the northern end of Palm Beach County, with waterfront homes, marinas, gated "
            "communities and a steady mix of local businesses. Security Systems & More installs and "
            "monitors security cameras and access control throughout Jupiter and nearby Tequesta."
        ),
        "properties": [
            ("Waterfront homes", "Dock, seawall and entry coverage with weather-rated cameras built for salt air."),
            ("Marinas and boat yards", "Coverage for docks, dry storage, fuel areas and parking, with recording you can rely on after an incident."),
            ("Gated communities and HOAs", "Entrance gates, license plate cameras and amenity access control."),
            ("Restaurants and retail", "Storefront, register and back-door coverage for businesses along the waterfront and US-1."),
            ("Offices and light industrial", "Door access and yard coverage for professional and industrial buildings."),
        ],
        "local": (
            "Coastal weather is hard on outdoor equipment. We choose cameras and mounts made for it, and "
            "our monitoring tells us when a camera drops offline after a storm, so it gets fixed before "
            "you need the footage."
        ),
        "faq": [
            ("Do you cover Tequesta and Jupiter Inlet Colony too?",
             "Yes. We serve Jupiter and the surrounding communities in northern Palm Beach County, including Tequesta."),
            ("Can you add cameras to my dock or boat lift?",
             "Yes. We install weather-rated cameras for docks, lifts and seawalls, viewable from your phone."),
        ],
        "nearby": ["palm-beach-gardens", "stuart", "west-palm-beach"],
    },
    {
        "slug": "fort-lauderdale",
        "name": "Fort Lauderdale",
        "county": "Broward County",
        "intro": (
            "Fort Lauderdale is the southern edge of the area we serve. Security Systems & More installs "
            "and monitors security cameras and access control for Fort Lauderdale businesses, marinas, "
            "condo buildings and homes, with the same 24/7 system health monitoring we provide across "
            "South Florida."
        ),
        "properties": [
            ("Marinas and marine businesses", "Dock, yard and parking coverage for marinas, boat dealers and marine service businesses along the New River and Intracoastal."),
            ("Condo and apartment buildings", "Lobby, garage, elevator and mail room cameras with door and garage access control."),
            ("Restaurants, bars and retail", "Coverage for Las Olas and beach-area businesses where fast access to footage matters."),
            ("Offices", "Door access, lobby coverage and after-hours monitoring for professional buildings."),
            ("Homes", "Waterfront and in-town homes that need reliable outdoor cameras and phone viewing."),
        ],
        "local": (
            "Condo associations and building managers often inherit systems they did not choose. We can "
            "survey the existing cameras and access control, explain what is working, and take over "
            "service and monitoring."
        ),
        "faq": [
            ("Do you serve all of Fort Lauderdale?",
             "Yes. We serve Fort Lauderdale and the rest of Broward County, along with Palm Beach, Martin and St. Lucie counties."),
            ("Can you install access control in our condo building?",
             "Yes. We install fob and keypad access for lobbies, garages, amenity rooms and mail rooms, with entry logs the board can review."),
        ],
        "nearby": ["boca-raton", "delray-beach", "boynton-beach"],
    },
    {
        "slug": "stuart",
        "name": "Stuart",
        "county": "Martin County",
        "intro": (
            "Stuart is the heart of Martin County and the Treasure Coast, with a historic downtown, "
            "marinas, waterfront homes and growing commercial areas. Security Systems & More installs and "
            "monitors security cameras and access control for Stuart, Palm City, Jensen Beach and the "
            "surrounding Martin County communities."
        ),
        "properties": [
            ("Downtown shops and restaurants", "Storefront, register and rear-entry coverage for downtown Stuart businesses."),
            ("Marinas and waterfront properties", "Dock and parking coverage with weather-rated cameras for the St. Lucie River and Indian River Lagoon."),
            ("HOAs and gated communities", "Gate access, license plate cameras and amenity access control."),
            ("Warehouses and contractors", "Yard and gate coverage for businesses with trucks, equipment and materials on site."),
            ("Homes", "Perimeter and entry coverage with phone viewing for full-time and seasonal residents."),
        ],
        "local": (
            "We bring the same system design and 24/7 health monitoring to the Treasure Coast that we "
            "provide in Palm Beach County, so Stuart clients know right away if a camera or recorder "
            "stops working."
        ),
        "faq": [
            ("Do you serve Palm City, Jensen Beach and Hobe Sound?",
             "Yes. We serve Stuart and the rest of Martin County, including Palm City, Jensen Beach, Port Salerno and Hobe Sound."),
            ("Can you monitor a system you did not install?",
             "Often, yes. We survey the existing equipment first, and if it is compatible we add 24/7 health monitoring."),
        ],
        "nearby": ["port-st-lucie", "jupiter", "palm-beach-gardens"],
    },
    {
        "slug": "port-st-lucie",
        "name": "Port St. Lucie",
        "county": "St. Lucie County",
        "intro": (
            "Port St. Lucie is a fast-growing city on the Treasure Coast, with new "
            "neighborhoods, planned communities, and new commercial and industrial buildings going up. "
            "Security Systems & More designs, installs and monitors security cameras and access control "
            "for Port St. Lucie homes, communities and businesses."
        ),
        "properties": [
            ("New planned communities and HOAs", "Entrance gates, license plate cameras, visitor management and amenity access designed in from the start."),
            ("New commercial and industrial buildings", "Camera and access systems planned with the build, so cabling and coverage are right the first time."),
            ("Retail and restaurants", "Coverage for storefronts, registers, parking lots and loading areas."),
            ("Medical offices", "Cameras and controlled access for patient areas, records and supply rooms."),
            ("Homes", "Outdoor and entry coverage with phone viewing for new and existing homes."),
        ],
        "local": (
            "For new construction, bringing us in early means the cabling, mounting points and network "
            "are planned before the walls close, which costs less and looks cleaner than adding cameras "
            "later."
        ),
        "faq": [
            ("Can you work with our builder on a new building?",
             "Yes. We can plan camera and access control cabling with your builder or electrician before drywall, then install and commission the system at the end of construction."),
            ("Do you serve Fort Pierce and St. Lucie West?",
             "Yes. We serve Port St. Lucie, St. Lucie West, Tradition, Fort Pierce and the rest of St. Lucie County."),
        ],
        "nearby": ["stuart", "jupiter", "palm-beach-gardens"],
    },
]
