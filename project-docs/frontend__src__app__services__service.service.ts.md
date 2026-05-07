# Service: ServiceService

Generated from `frontend/src/app/services/service.service.ts`.

## Source

- Path: `frontend/src/app/services/service.service.ts`

## Angular Service

- `class`: `ServiceService`
- (metadata not detected)

## Methods

- `chooseService(serviceId: number, clientId: number): Observable<Service>`
- `constructor(private http: HttpClient)`
- `createService(payload: ServiceCreate): Observable<Service>`
- `deleteService(serviceId: number): Observable<`
- `getAnnonceServices(annonceId: number): Observable<Service[]>`
- `getService(serviceId: number): Observable<Service>`
- `getServices(params?: { categorie?: string; annonce_id?: number | null }): Observable<Service[]>`
- `if(params?.annonce_id !== undefined && params?.annonce_id !== null)`
- `if(params?.categorie)`
- `markServiceDone(serviceId: number): Observable<Service>`
- `updateService(serviceId: number, payload: ServiceUpdate): Observable<Service>`
