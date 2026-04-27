import Foundation
import PDFKit
import Vision
import AppKit

struct PageOCR: Codable {
    let pageNumber: Int
    let text: String
}

struct OCRDocument: Codable {
    let sourcePDF: String
    let pageCount: Int
    let generatedAt: String
    let engine: String
    let languages: [String]
    let pages: [PageOCR]
}

func isoTimestamp() -> String {
    let formatter = ISO8601DateFormatter()
    formatter.formatOptions = [.withInternetDateTime, .withFractionalSeconds]
    return formatter.string(from: Date())
}

func sanitizeName(_ name: String) -> String {
    let invalid = CharacterSet(charactersIn: "/:\\?%*|\"<>")
    let parts = name.components(separatedBy: invalid)
    return parts.joined(separator: "_")
}

func renderPageImage(_ page: PDFPage, scale: CGFloat) -> CGImage? {
    let pageRect = page.bounds(for: .mediaBox)
    let outputRect = CGRect(x: 0, y: 0, width: pageRect.width * scale, height: pageRect.height * scale)
    let image = NSImage(size: outputRect.size)
    image.lockFocus()
    NSColor.white.setFill()
    NSBezierPath(rect: outputRect).fill()
    guard let ctx = NSGraphicsContext.current?.cgContext else {
        image.unlockFocus()
        return nil
    }
    ctx.saveGState()
    ctx.scaleBy(x: scale, y: scale)
    page.draw(with: .mediaBox, to: ctx)
    ctx.restoreGState()
    image.unlockFocus()

    guard let tiff = image.tiffRepresentation,
          let bitmap = NSBitmapImageRep(data: tiff),
          let cgImage = bitmap.cgImage else {
        return nil
    }
    return cgImage
}

func ocrPage(_ page: PDFPage, languages: [String], scale: CGFloat) throws -> String {
    guard let cgImage = renderPageImage(page, scale: scale) else {
        return ""
    }

    let request = VNRecognizeTextRequest()
    request.recognitionLanguages = languages
    request.recognitionLevel = .accurate
    request.usesLanguageCorrection = true
    request.minimumTextHeight = 0.008

    let handler = VNImageRequestHandler(cgImage: cgImage)
    try handler.perform([request])

    let lines = (request.results ?? []).compactMap { $0.topCandidates(1).first?.string }
    return lines.joined(separator: "\n").trimmingCharacters(in: .whitespacesAndNewlines)
}

if CommandLine.arguments.count < 3 {
    fputs("Usage: swift ocr_pdf_to_article_resources.swift <pdf_path> <article_resources_dir>\n", stderr)
    exit(1)
}

let pdfPath = CommandLine.arguments[1]
let resourcesDir = CommandLine.arguments[2]
let pdfURL = URL(fileURLWithPath: pdfPath)
let resourcesURL = URL(fileURLWithPath: resourcesDir)

guard let pdf = PDFDocument(url: pdfURL) else {
    fputs("Failed to open PDF: \(pdfPath)\n", stderr)
    exit(1)
}

let baseName = sanitizeName(pdfURL.deletingPathExtension().lastPathComponent)
let outputDir = resourcesURL.appendingPathComponent("\(baseName)_ocr", isDirectory: true)
let fileManager = FileManager.default
try fileManager.createDirectory(at: outputDir, withIntermediateDirectories: true)

let markdownURL = outputDir.appendingPathComponent("\(baseName).md")
let jsonURL = outputDir.appendingPathComponent("\(baseName).json")

let markdownHeader = """
# \(pdfURL.deletingPathExtension().lastPathComponent)

- Source PDF: `\(pdfPath)`
- Page count: \(pdf.pageCount)
- OCR engine: Apple Vision (`VNRecognizeTextRequest`)
- OCR languages: `zh-Hans`, `en-US`
- Generated at: \(isoTimestamp())

---

"""

try markdownHeader.write(to: markdownURL, atomically: true, encoding: .utf8)

let languages = ["zh-Hans", "en-US"]
let scale: CGFloat = 2.0
var pages: [PageOCR] = []
pages.reserveCapacity(pdf.pageCount)

for pageIndex in 0..<pdf.pageCount {
    autoreleasepool {
        guard let page = pdf.page(at: pageIndex) else {
            return
        }

        do {
            let text = try ocrPage(page, languages: languages, scale: scale)
            let pageNumber = pageIndex + 1
            pages.append(PageOCR(pageNumber: pageNumber, text: text))

            let pageBlock = """

## Page \(pageNumber)

```text
\(text)
```

"""
            if let handle = try? FileHandle(forWritingTo: markdownURL) {
                try? handle.seekToEnd()
                if let data = pageBlock.data(using: .utf8) {
                    try? handle.write(contentsOf: data)
                }
                try? handle.close()
            }

            print("OCR page \(pageNumber)/\(pdf.pageCount)")
        } catch {
            let pageNumber = pageIndex + 1
            pages.append(PageOCR(pageNumber: pageNumber, text: ""))
            print("OCR page \(pageNumber)/\(pdf.pageCount) failed: \(error)")
        }
    }
}

let document = OCRDocument(
    sourcePDF: pdfPath,
    pageCount: pdf.pageCount,
    generatedAt: isoTimestamp(),
    engine: "Apple Vision VNRecognizeTextRequest",
    languages: languages,
    pages: pages
)

let encoder = JSONEncoder()
encoder.outputFormatting = [.prettyPrinted, .sortedKeys, .withoutEscapingSlashes]
let jsonData = try encoder.encode(document)
try jsonData.write(to: jsonURL)

print("DONE")
print(markdownURL.path)
print(jsonURL.path)
