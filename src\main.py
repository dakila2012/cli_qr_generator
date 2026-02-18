import argparse
import qrcode
import sys

def main():
    parser = argparse.ArgumentParser(description='CLI QR Code Generator')
    parser.add_argument('data', help='Data (text/URL) to encode in the QR code')
    parser.add_argument('-o', '--output', default='qrcode.png', help='Output image file (default: qrcode.png)')
    parser.add_argument('--box-size', type=int, default=10, help='Size of each box (default: 10)')
    parser.add_argument('--border', type=int, default=4, help='Border thickness in boxes (default: 4)')
    parser.add_argument('--error-correction', choices=['L', 'M', 'Q', 'H'], default='M',
                        help='Error correction level: L(7%), M(15%), Q(25%), H(30%) (default: M)')

    args = parser.parse_args()

    qr = qrcode.QRCode(
        version=None,  # Auto-fit
        error_correction=getattr(qrcode.constants, f'ERROR_CORRECT_{args.error_correction}'),
        box_size=args.box_size,
        border=args.border,
    )

    qr.add_data(args.data)
    qr.make(fit=True)

    img = qr.make_image(fill_color='black', back_color='white')
    img.save(args.output)
    print(f'QR code saved to: {args.output}', file=sys.stderr)

if __name__ == '__main__':
    main()
