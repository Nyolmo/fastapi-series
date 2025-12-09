from fastapi import FastAPI, HTTPException
from schemas import Band, GenreURLChoices


 
app = FastAPI() 




BANDS = [
    {
        "id": 1,
        "name": "Linkin Park",
        "genre": "Nu Metal",
        "albums": [
            {"name": "Hybrid Theory", "release_date": "2000"},
            {"name": "Meteora", "release_date": "2003"},
            {"name": "Minutes to Midnight", "release_date": "2007"}
        ]
    },
    {
        "id": 2,
        "name": "Coldplay",
        "genre": "Alternative Rock",
        "albums": [
            {"name": "Parachutes", "release_date": "2000"},
            {"name": "A Rush of Blood to the Head", "release_date": "2002"},
            {"name": "Viva la Vida", "release_date": "2008"}
        ]
    },
    {
        "id": 3,
        "name": "Imagine Dragons",
        "genre": "Pop Rock",
        "albums": [
            {"name": "Night Visions", "release_date": "2012"},
            {"name": "Smoke + Mirrors", "release_date": "2015"},
            {"name": "Evolve", "release_date": "2017"}
        ]
    },
    {
        "id": 4,
        "name": "Metallica",
        "genre": "Heavy Metal",
        "albums": [
            {"name": "Master of Puppets", "release_date": "1986"},
            {"name": "Metallica (Black Album)", "release_date": "1991"},
            {"name": "Ride the Lightning", "release_date": "1984"}
        ]
    },
    {
        "id": 5,
        "name": "Maroon 5",
        "genre": "Pop",
        "albums": [
            {"name": "Songs About Jane", "release_date": "2002"},
            {"name": "Overexposed", "release_date": "2012"},
            {"name": "V", "release_date": "2014"}
        ]
    },
    {
        "id": 6,
        "name": "The Weeknd",
        "genre": "R&B",
        "albums": [
            {"name": "Beauty Behind the Madness", "release_date": "2015"},
            {"name": "Starboy", "release_date": "2016"},
            {"name": "After Hours", "release_date": "2020"}
        ]
    },
    {
        "id": 7,
        "name": "Nirvana",
        "genre": "Grunge",
        "albums": [
            {"name": "Nevermind", "release_date": "1991"},
            {"name": "In Utero", "release_date": "1993"}
        ]
    },
    {
        "id": 8,
        "name": "Green Day",
        "genre": "Punk Rock",
        "albums": [
            {"name": "Dookie", "release_date": "1994"},
            {"name": "American Idiot", "release_date": "2004"}
        ]
    },
    {
        "id": 9,
        "name": "Daft Punk",
        "genre": "Electronic",
        "albums": [
            {"name": "Homework", "release_date": "1997"},
            {"name": "Discovery", "release_date": "2001"},
            {"name": "Random Access Memories", "release_date": "2013"}
        ]
    },
    {
        "id": 10,
        "name": "Queen",
        "genre": "Rock",
        "albums": [
            {"name": "A Night at the Opera", "release_date": "1975"},
            {"name": "News of the World", "release_date": "1977"}
        ]
    }
]


@app.get("/bands")
async def bands(
      genre:GenreURLChoices | None = None, has_albums:bool = False
      ) -> list[Band]:
    
        band_list = [Band(**b) for b in BANDS]
        if genre:
                band_list = [
                      b for b in band_list if b.genre.lower() == genre.value
                ]
        if has_albums:
              band_list = [b for b in band_list if len(b.albums) > 0]
                 
                
            

        return band_list

@app.get("/band/{band_id}")
async def band(band_id:int) -> Band:
    band = next((Band(**b) for b in BANDS if b['id'] == band_id), None)
    if band is None:
        #status code 404
        raise HTTPException(status_code=404, detail='Band not found')
    
    return band

#@app.get("/band/genre/{genre}")
#async def bands_for_genre(genre:GenreURLChoices) -> list[dict]:
 #   return [b for b in BANDS if b['genre'].lower() == genre.value]

