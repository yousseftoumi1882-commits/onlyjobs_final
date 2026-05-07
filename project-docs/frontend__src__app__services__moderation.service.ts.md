# Service: ModerationService

Generated from `frontend/src/app/services/moderation.service.ts`.

## Source

- Path: `frontend/src/app/services/moderation.service.ts`

## Angular Service

- `class`: `ModerationService`
- (metadata not detected)

## Methods

- `constructor(private http: HttpClient)`
- `getPendingAnnonces(): Observable<PendingAnnonce[]>`
- `getPendingProfils(): Observable<PendingProfil[]>`
- `getReports(): Observable<Report[]>`
- `setAnnonceStatus(annonceId: number, statut: 'accepte' | 'rejete' | 'en_attente'): Observable<any>`
- `setProfilStatus(profilId: number, statut: 'accepte' | 'rejete' | 'en_attente'): Observable<any>`
- `setReportStatus(reportId: number, statut: 'en_attente' | 'traite' | 'rejete'): Observable<Report>`
