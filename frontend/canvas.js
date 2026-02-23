// Canvas drawing functionality
class SignatureCanvas {
    constructor(canvasId) {
        this.canvas = document.getElementById(canvasId);
        this.context = this.canvas.getContext('2d');
        this.isDrawing = false;
        this.lastX = 0;
        this.lastY = 0;
        this.paths = []; // Store paths for undo functionality

        this.setupCanvas();
    }

    setupCanvas() {
        this.canvas.addEventListener('mousedown', (e) => this.startDrawing(e));
        this.canvas.addEventListener('mousemove', (e) => this.draw(e));
        this.canvas.addEventListener('mouseup', () => this.stopDrawing());
        this.canvas.addEventListener('mouseout', () => this.stopDrawing());

        // Touch support for mobile
        this.canvas.addEventListener('touchstart', (e) => this.handleTouch(e, 'start'));
        this.canvas.addEventListener('touchmove', (e) => this.handleTouch(e, 'move'));
        this.canvas.addEventListener('touchend', () => this.stopDrawing());
    }

    handleTouch(e, type) {
        e.preventDefault();
        const touch = e.touches[0];
        const mouseEvent = new MouseEvent(type === 'start' ? 'mousedown' : 'mousemove', {
            clientX: touch.clientX,
            clientY: touch.clientY
        });
        this.canvas.dispatchEvent(mouseEvent);
    }

    startDrawing(e) {
        this.isDrawing = true;
        const rect = this.canvas.getBoundingClientRect();
        this.lastX = e.clientX - rect.left;
        this.lastY = e.clientY - rect.top;
        this.paths.push([]);
    }

    draw(e) {
        if (!this.isDrawing) return;

        const rect = this.canvas.getBoundingClientRect();
        const x = e.clientX - rect.left;
        const y = e.clientY - rect.top;

        this.context.strokeStyle = '#1e40af';
        this.context.lineWidth = 2;
        this.context.lineCap = 'round';
        this.context.lineJoin = 'round';

        this.context.beginPath();
        this.context.moveTo(this.lastX, this.lastY);
        this.context.lineTo(x, y);
        this.context.stroke();

        // Store the path data for undo
        if (this.paths.length > 0) {
            this.paths[this.paths.length - 1].push({x, y});
        }

        this.lastX = x;
        this.lastY = y;
    }

    stopDrawing() {
        this.isDrawing = false;
    }

    clear() {
        this.context.clearRect(0, 0, this.canvas.width, this.canvas.height);
        this.paths = [];
    }

    undo() {
        if (this.paths.length > 0) {
            this.paths.pop();
            this.redraw();
        }
    }

    redraw() {
        this.context.clearRect(0, 0, this.canvas.width, this.canvas.height);
        this.context.strokeStyle = '#1e40af';
        this.context.lineWidth = 2;
        this.context.lineCap = 'round';
        this.context.lineJoin = 'round';

        for (let path of this.paths) {
            if (path.length === 0) continue;
            this.context.beginPath();
            this.context.moveTo(path[0].x, path[0].y);
            for (let point of path) {
                this.context.lineTo(point.x, point.y);
            }
            this.context.stroke();
        }
    }

    getImageData() {
        return this.canvas.toDataURL('image/png');
    }

    getSignatureData() {
        // Extract signature features for ML model
        return {
            image: this.getImageData(),
            timestampsData: this.paths,
            boundingBox: this.calculateBoundingBox(),
            pathCount: this.paths.length
        };
    }

    calculateBoundingBox() {
        let minX = this.canvas.width, maxX = 0;
        let minY = this.canvas.height, maxY = 0;

        for (let path of this.paths) {
            for (let point of path) {
                minX = Math.min(minX, point.x);
                maxX = Math.max(maxX, point.x);
                minY = Math.min(minY, point.y);
                maxY = Math.max(maxY, point.y);
            }
        }

        return {minX, maxX, minY, maxY, width: maxX - minX, height: maxY - minY};
    }
}

// Initialize canvases
let signatureCanvas;
let verifyCanvas;

document.addEventListener('DOMContentLoaded', () => {
    signatureCanvas = new SignatureCanvas('signatureCanvas');
    verifyCanvas = new SignatureCanvas('verifyCanvas');
});

function clearCanvas() {
    signatureCanvas.clear();
}

function undoSignature() {
    signatureCanvas.undo();
}

function clearVerifyCanvas() {
    verifyCanvas.clear();
}

function undoVerifySignature() {
    verifyCanvas.undo();
}
