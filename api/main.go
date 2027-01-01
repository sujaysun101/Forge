package main

import (
	"encoding/json"
	"fmt"
	"log"
	"math"
	"net/http"
	"os"
	"sync/atomic"
	"time"
)

var allowedPrimitives = map[string]bool{
	"box": true, "cylinder": true, "sphere": true, "polygon_extrude": true,
}

var allowedOps = map[string]bool{
	"union": true, "subtract": true, "intersect": true,
}

type FeatureNode struct {
	ID         string    `json:"id"`
	Primitive  string    `json:"primitive"`
	Operation  string    `json:"operation"`
	Dimensions []float64 `json:"dimensions"`
}

type ValidateGraphRequest struct {
	ProjectName string        `json:"project_name"`
	Features    []FeatureNode `json:"features"`
}

var validatedGraphs atomic.Int64

func validateFeatureGraph(req ValidateGraphRequest) error {
	if len(req.Features) == 0 || len(req.Features) > 256 {
		return fmt.Errorf("features must contain between 1 and 256 nodes")
	}
	for i, f := range req.Features {
		if !allowedPrimitives[f.Primitive] {
			return fmt.Errorf("feature[%d]: unsupported primitive %q", i, f.Primitive)
		}
		if f.Operation != "" && !allowedOps[f.Operation] {
			return fmt.Errorf("feature[%d]: unsupported CSG operation %q", i, f.Operation)
		}
		if len(f.Dimensions) == 0 || len(f.Dimensions) > 8 {
			return fmt.Errorf("feature[%d]: dimensions count out of bounds", i)
		}
		for _, d := range f.Dimensions {
			if math.IsNaN(d) || math.IsInf(d, 0) || d <= 0 || d > 10000 {
				return fmt.Errorf("feature[%d]: dimension must be finite and in (0, 10000]", i)
			}
		}
	}
	return nil
}

func writeJSON(w http.ResponseWriter, status int, payload any) {
	w.Header().Set("Content-Type", "application/json; charset=utf-8")
	w.Header().Set("X-Content-Type-Options", "nosniff")
	w.Header().Set("X-Frame-Options", "DENY")
	w.WriteHeader(status)
	_ = json.NewEncoder(w).Encode(payload)
}

func newMux() *http.ServeMux {
	mux := http.NewServeMux()
	mux.HandleFunc("GET /health", func(w http.ResponseWriter, r *http.Request) {
		writeJSON(w, http.StatusOK, map[string]string{"status": "ok", "service": "forge-cad-api"})
	})
	mux.HandleFunc("GET /metrics", func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "text/plain; version=0.0.4; charset=utf-8")
		_, _ = fmt.Fprintf(w, "# HELP forge_validated_graphs_total CSG graphs validated\n# TYPE forge_validated_graphs_total counter\nforge_validated_graphs_total %d\n", validatedGraphs.Load())
	})
	mux.HandleFunc("POST /api/geometry/validate", func(w http.ResponseWriter, r *http.Request) {
		r.Body = http.MaxBytesReader(w, r.Body, 1<<20)
		var req ValidateGraphRequest
		if err := json.NewDecoder(r.Body).Decode(&req); err != nil {
			writeJSON(w, http.StatusBadRequest, map[string]string{"error": "invalid json payload"})
			return
		}
		if err := validateFeatureGraph(req); err != nil {
			writeJSON(w, http.StatusUnprocessableEntity, map[string]string{"error": err.Error()})
			return
		}
		validatedGraphs.Add(1)
		writeJSON(w, http.StatusOK, map[string]any{"valid": true, "feature_count": len(req.Features)})
	})
	return mux
}

func main() {
	port := os.Getenv("PORT")
	if port == "" {
		port = "8092"
	}
	srv := &http.Server{
		Addr:              ":" + port,
		Handler:           newMux(),
		ReadHeaderTimeout: 5 * time.Second,
		ReadTimeout:       15 * time.Second,
		WriteTimeout:      15 * time.Second,
	}
	log.Printf("forge-cad-api listening on :%s", port)
	log.Fatal(srv.ListenAndServe())
}
