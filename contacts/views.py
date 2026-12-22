from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.contrib import messages
from .models import Contact
import csv
import io


@login_required
def contact_list(request):
    """Display all user contacts."""
    contacts = Contact.objects.filter(user=request.user)
    return render(request, 'contacts/list.html', {'contacts': contacts})


@login_required
def add_contact(request):
    """Add a new contact."""
    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        email = request.POST.get('email', '')
        
        if name and phone:
            try:
                Contact.objects.create(
                    user=request.user,
                    name=name,
                    phone=phone,
                    email=email
                )
                messages.success(request, f'Contact "{name}" added successfully!')
                return redirect('contacts:list')
            except Exception as e:
                messages.error(request, f'Error: {str(e)}')
        else:
            messages.error(request, 'Name and phone are required.')
    
    return render(request, 'contacts/add.html')


@login_required
@require_POST
def delete_contact(request, contact_id):
    """Delete a contact."""
    contact = get_object_or_404(Contact, id=contact_id, user=request.user)
    contact_name = contact.name
    contact.delete()
    messages.success(request, f'Contact "{contact_name}" deleted successfully!')
    return redirect('contacts:list')


@login_required
def import_contacts(request):
    """Import contacts from CSV or VCF files."""
    if request.method == 'POST':
        if 'csv_file' not in request.FILES and 'vcf_file' not in request.FILES:
            messages.error(request, 'Please select a file to import.')
            return render(request, 'contacts/import.html')
        
        # Handle CSV import
        if 'csv_file' in request.FILES:
            csv_file = request.FILES['csv_file']
            
            if not csv_file.name.lower().endswith('.csv'):
                messages.error(request, 'Please upload a CSV file.')
                return render(request, 'contacts/import.html')
            
            try:
                decoded_file = csv_file.read().decode('utf-8-sig')
                io_string = io.StringIO(decoded_file)
                reader = csv.DictReader(io_string)
                
                count = 0
                for row in reader:
                    name = (row.get('name') or '').strip()
                    phone = (row.get('phone') or '').strip()
                    email = (row.get('email') or '').strip()
                    
                    if name and phone:
                        try:
                            Contact.objects.create(
                                user=request.user,
                                name=name,
                                phone=phone,
                                email=email
                            )
                            count += 1
                        except:
                            pass  # Skip duplicates
                
                messages.success(request, f'Successfully imported {count} contacts from CSV!')
                return redirect('contacts:list')
            
            except Exception as e:
                messages.error(request, f'Error reading CSV file: {str(e)}')
        
        # Handle VCF import
        elif 'vcf_file' in request.FILES:
            vcf_file = request.FILES['vcf_file']
            
            if not vcf_file.name.lower().endswith('.vcf'):
                messages.error(request, 'Please upload a VCF file.')
                return render(request, 'contacts/import.html')
            
            try:
                decoded_file = vcf_file.read().decode('utf-8')
                lines = decoded_file.splitlines()
                
                count = 0
                current_name = ''
                current_phone = ''
                
                for line in lines:
                    line = line.strip()
                    
                    if line.startswith('FN:'):
                        current_name = line.replace('FN:', '').strip()
                    elif line.startswith('TEL'):
                        current_phone = line.split(':')[-1].strip()
                    elif line.startswith('END:VCARD'):
                        if current_name and current_phone:
                            try:
                                Contact.objects.create(
                                    user=request.user,
                                    name=current_name,
                                    phone=current_phone
                                )
                                count += 1
                            except:
                                pass  # Skip duplicates
                        current_name = ''
                        current_phone = ''
                
                messages.success(request, f'Successfully imported {count} contacts from VCF!')
                return redirect('contacts:list')
            
            except Exception as e:
                messages.error(request, f'Error reading VCF file: {str(e)}')
    
    return render(request, 'contacts/import.html')
