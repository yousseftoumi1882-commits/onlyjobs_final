# Service: AnnonceService

Generated from `frontend/src/app/services/annonce.service.ts`.

## Source

- Path: `frontend/src/app/services/annonce.service.ts`

## Angular Service

- `class`: `AnnonceService`
- (metadata not detected)

## Methods

- `constructor(private http: HttpClient)`
- `createAnnonce(annonce: AnnonceCreate): Observable<Annonce>`
- `deleteAnnonce(id: number): Observable<`
- `getAnnonce(id: number): Observable<Annonce>`
- `getAnnonces(): Observable<Annonce[]>`
- `getAnnoncesByFreelancer(freelancerId: number): Observable<Annonce[]>`
- `getImageUrl(imagePath: string | undefined): string`
- `updateAnnonce(id: number, annonce: AnnonceUpdate): Observable<Annonce>`
- `uploadImage(file: File): Observable<UploadResponse>`
