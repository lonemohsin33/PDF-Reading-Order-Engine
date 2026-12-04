# Submission notes

- Piper, all TTS providers, audio endpoints, audio UI, ONNX model metadata, and speech-generation dependencies have been removed from this project package.
- The project scope is now a rule-based PDF reading-order engine. It does not serve, run, train, or test a speech or machine-learning model.
- The core implementation is in `app/reading_engine/engine.py`; PDF coordinate extraction is in `app/documents/parser.py`.
- The 95% pairwise ordering accuracy is a proposed acceptance target, not a measured result. Build and run the synthetic benchmark before reporting it as achieved.
- The package includes an MIT licence. Publish this exact code and licence on the repository default branch and provide its public URL in the submission.
- Do not include real personal data, credentials, live production data, or confidential code.
