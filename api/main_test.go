package main

import (
	"bytes"
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"testing"
)

func TestValidateCSGFeatureGraph(t *testing.T) {
	mux := newMux()
	okPayload, _ := json.Marshal(ValidateGraphRequest{
		ProjectName: "Bracket",
		Features: []FeatureNode{
			{ID: "f1", Primitive: "box", Operation: "union", Dimensions: []float64{40, 20, 10}},
			{ID: "f2", Primitive: "cylinder", Operation: "subtract", Dimensions: []float64{5, 12}},
		},
	})
	rec := httptest.NewRecorder()
	mux.ServeHTTP(rec, httptest.NewRequest(http.MethodPost, "/api/geometry/validate", bytes.NewReader(okPayload)))
	if rec.Code != http.StatusOK {
		t.Fatalf("expected 200, got %d: %s", rec.Code, rec.Body.String())
	}

	badPayload, _ := json.Marshal(ValidateGraphRequest{
		ProjectName: "Bad",
		Features:    []FeatureNode{{ID: "f1", Primitive: "box", Dimensions: []float64{-1, 10, 10}}},
	})
	rec = httptest.NewRecorder()
	mux.ServeHTTP(rec, httptest.NewRequest(http.MethodPost, "/api/geometry/validate", bytes.NewReader(badPayload)))
	if rec.Code != http.StatusUnprocessableEntity {
		t.Fatalf("expected 422 for negative dimension, got %d", rec.Code)
	}
}
