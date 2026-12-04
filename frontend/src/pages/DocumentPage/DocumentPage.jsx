import { useEffect, useState } from "react"
import { getDocumentProgress, getDocumentPages, getDocumentPage } from "../../api/documents"
import ProcessingStatus from "../../components/ProcessingStatus/ProcessingStatus"
import PageViewer from "../../components/PageViewer/PageViewer"
import "./DocumentPage.css"

export default function DocumentPage({ documentId }) {
  const [title, setTitle] = useState("")
  const [status, setStatus] = useState("processing")
  const [progress, setProgress] = useState(0)
  const [processedPages, setProcessedPages] = useState(0)
  const [totalPages, setTotalPages] = useState(0)
  const [availablePages, setAvailablePages] = useState(0)
  const [currentPage, setCurrentPage] = useState(1)
  const [page, setPage] = useState(null)
  const [loading, setLoading] = useState(false)
  const loadPage = async (number) => { if (!documentId || number < 1 || (availablePages && number > availablePages)) return; setLoading(true); try { const result = await getDocumentPage(documentId, number); setPage(result); setCurrentPage(number) } catch (error) { console.error("Failed to load page:", error) } finally { setLoading(false) } }
  useEffect(() => { if (!documentId) return; let interval; let active = true; const check = async () => { try { const p = await getDocumentProgress(documentId); if (!active) return; setTitle(p.title || "Untitled"); setStatus(p.status); setProgress(p.progress || 0); setProcessedPages(p.processed_pages || 0); setTotalPages(p.total_pages || 0); const pages = await getDocumentPages(documentId); if (!active) return; const count = pages.pages?.length || 0; setAvailablePages(count); if (count && !page) await loadPage(1); if (p.status === "completed" || p.status === "failed") clearInterval(interval) } catch (error) { console.error("Progress polling failed:", error) } }; check(); interval = setInterval(check, 1200); return () => { active = false; clearInterval(interval) } }, [documentId]);
  return <div className="document-page"><header className="document-header"><div className="app-name">PDF Reader</div><div className="book-title">{title}</div></header>{status !== "completed" && <ProcessingStatus status={status} processedPages={processedPages} totalPages={totalPages} progress={progress} availablePages={availablePages} />}<PageViewer page={page} currentPage={currentPage} availablePages={availablePages} totalPages={totalPages} loading={loading} onPrevious={() => loadPage(currentPage - 1)} onNext={() => loadPage(currentPage + 1)} /></div>
}
