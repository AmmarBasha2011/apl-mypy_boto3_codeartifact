"""مولّد تلقائياً — مكتبة mypy_boto3_codeartifact لـ APL.

مكتبة mypy_boto3_codeartifact للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mypy_boto3_codeartifact، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MYPY_BOTO3_CODEARTIFACT_FUNCS = {
    "مكتبة_باجيناتور_قائمة_اسوسياتيد_باكاجيس_باجيناتور": "mypy_boto3_codeartifact.paginator.ListAssociatedPackagesPaginator",
    "مكتبة_باجيناتور_قائمة_اسوسياتيد_باكاجيس_باجيناتور_باجينات": "mypy_boto3_codeartifact.paginator.ListAssociatedPackagesPaginator.paginate",
    "مكتبة_باجيناتور_قائمة_الويد_ريبوسيتوريس_فور_جمّع_باجيناتور": "mypy_boto3_codeartifact.paginator.ListAllowedRepositoriesForGroupPaginator",
    "مكتبة_باجيناتور_قائمة_الويد_ريبوسيتوريس_فور_جمّع_باجيناتور_باجينات": "mypy_boto3_codeartifact.paginator.ListAllowedRepositoriesForGroupPaginator.paginate",
    "مكتبة_باجيناتور_قائمة_باكاج_جراوبس_باجيناتور": "mypy_boto3_codeartifact.paginator.ListPackageGroupsPaginator",
    "مكتبة_باجيناتور_قائمة_باكاج_جراوبس_باجيناتور_باجينات": "mypy_boto3_codeartifact.paginator.ListPackageGroupsPaginator.paginate",
    "مكتبة_باجيناتور_قائمة_باكاج_فيرسيون_اسيتس_باجيناتور": "mypy_boto3_codeartifact.paginator.ListPackageVersionAssetsPaginator",
    "مكتبة_باجيناتور_قائمة_باكاج_فيرسيون_اسيتس_باجيناتور_باجينات": "mypy_boto3_codeartifact.paginator.ListPackageVersionAssetsPaginator.paginate",
    "مكتبة_باجيناتور_قائمة_باكاج_فيرسيونس_باجيناتور": "mypy_boto3_codeartifact.paginator.ListPackageVersionsPaginator",
    "مكتبة_باجيناتور_قائمة_باكاج_فيرسيونس_باجيناتور_باجينات": "mypy_boto3_codeartifact.paginator.ListPackageVersionsPaginator.paginate",
    "مكتبة_باجيناتور_قائمة_باكاجيس_باجيناتور": "mypy_boto3_codeartifact.paginator.ListPackagesPaginator",
    "مكتبة_باجيناتور_قائمة_باكاجيس_باجيناتور_باجينات": "mypy_boto3_codeartifact.paginator.ListPackagesPaginator.paginate",
    "مكتبة_باجيناتور_قائمة_دومينس_باجيناتور": "mypy_boto3_codeartifact.paginator.ListDomainsPaginator",
    "مكتبة_باجيناتور_قائمة_دومينس_باجيناتور_باجينات": "mypy_boto3_codeartifact.paginator.ListDomainsPaginator.paginate",
    "مكتبة_باجيناتور_قائمة_ريبوسيتوريس_باجيناتور": "mypy_boto3_codeartifact.paginator.ListRepositoriesPaginator",
    "مكتبة_باجيناتور_قائمة_ريبوسيتوريس_باجيناتور_باجينات": "mypy_boto3_codeartifact.paginator.ListRepositoriesPaginator.paginate",
    "مكتبة_باجيناتور_قائمة_ريبوسيتوريس_ين_دومين_باجيناتور": "mypy_boto3_codeartifact.paginator.ListRepositoriesInDomainPaginator",
    "مكتبة_باجيناتور_قائمة_ريبوسيتوريس_ين_دومين_باجيناتور_باجينات": "mypy_boto3_codeartifact.paginator.ListRepositoriesInDomainPaginator.paginate",
    "مكتبة_باجيناتور_قائمة_سوب_باكاج_جراوبس_باجيناتور": "mypy_boto3_codeartifact.paginator.ListSubPackageGroupsPaginator",
    "مكتبة_باجيناتور_قائمة_سوب_باكاج_جراوبس_باجيناتور_باجينات": "mypy_boto3_codeartifact.paginator.ListSubPackageGroupsPaginator.paginate",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت": "mypy_boto3_codeartifact.client.CodeArtifactClient",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_إنشاء_باكاج_جمّع": "mypy_boto3_codeartifact.client.CodeArtifactClient.create_package_group",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_إنشاء_دومين": "mypy_boto3_codeartifact.client.CodeArtifactClient.create_domain",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_إنشاء_ريبوسيتوري": "mypy_boto3_codeartifact.client.CodeArtifactClient.create_repository",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_احذف_باكاج": "mypy_boto3_codeartifact.client.CodeArtifactClient.delete_package",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_احذف_باكاج_جمّع": "mypy_boto3_codeartifact.client.CodeArtifactClient.delete_package_group",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_احذف_باكاج_فيرسيونس": "mypy_boto3_codeartifact.client.CodeArtifactClient.delete_package_versions",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_احذف_دومين": "mypy_boto3_codeartifact.client.CodeArtifactClient.delete_domain",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_احذف_دومين_بيرميسيونس_بوليسي": "mypy_boto3_codeartifact.client.CodeArtifactClient.delete_domain_permissions_policy",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_احذف_ريبوسيتوري": "mypy_boto3_codeartifact.client.CodeArtifactClient.delete_repository",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_احذف_ريبوسيتوري_بيرميسيونس_بوليسي": "mypy_boto3_codeartifact.client.CodeArtifactClient.delete_repository_permissions_policy",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_اسوسيات_يكستيرنال_كونيكتيون": "mypy_boto3_codeartifact.client.CodeArtifactClient.associate_external_connection",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_انسخ_باكاج_فيرسيونس": "mypy_boto3_codeartifact.client.CodeArtifactClient.copy_package_versions",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_بوبليش_باكاج_فيرسيون": "mypy_boto3_codeartifact.client.CodeArtifactClient.publish_package_version",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_بوت_باكاج_وريجين_كونفيجوراتيون": "mypy_boto3_codeartifact.client.CodeArtifactClient.put_package_origin_configuration",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_بوت_دومين_بيرميسيونس_بوليسي": "mypy_boto3_codeartifact.client.CodeArtifactClient.put_domain_permissions_policy",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_بوت_ريبوسيتوري_بيرميسيونس_بوليسي": "mypy_boto3_codeartifact.client.CodeArtifactClient.put_repository_permissions_policy",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_تاج_ريساورك": "mypy_boto3_codeartifact.client.CodeArtifactClient.tag_resource",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_جلب_اسوسياتيد_باكاج_جمّع": "mypy_boto3_codeartifact.client.CodeArtifactClient.get_associated_package_group",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_جلب_اوثوريزاتيون_توكين": "mypy_boto3_codeartifact.client.CodeArtifactClient.get_authorization_token",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_جلب_باجيناتور": "mypy_boto3_codeartifact.client.CodeArtifactClient.get_paginator",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_جلب_باكاج_فيرسيون_اسيت": "mypy_boto3_codeartifact.client.CodeArtifactClient.get_package_version_asset",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_جلب_باكاج_فيرسيون_ريدم": "mypy_boto3_codeartifact.client.CodeArtifactClient.get_package_version_readme",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_جلب_دومين_بيرميسيونس_بوليسي": "mypy_boto3_codeartifact.client.CodeArtifactClient.get_domain_permissions_policy",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_جلب_ريبوسيتوري_بيرميسيونس_بوليسي": "mypy_boto3_codeartifact.client.CodeArtifactClient.get_repository_permissions_policy",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_جلب_ريبوسيتوري_يندبوينت": "mypy_boto3_codeartifact.client.CodeArtifactClient.get_repository_endpoint",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_جينيرات_بريسيجنيد_ورل": "mypy_boto3_codeartifact.client.CodeArtifactClient.generate_presigned_url",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_حدّث_باكاج_جمّع": "mypy_boto3_codeartifact.client.CodeArtifactClient.update_package_group",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_حدّث_باكاج_جمّع_وريجين_كونفيجوراتيون": "mypy_boto3_codeartifact.client.CodeArtifactClient.update_package_group_origin_configuration",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_حدّث_باكاج_فيرسيونس_ستاتوس": "mypy_boto3_codeartifact.client.CodeArtifactClient.update_package_versions_status",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_حدّث_ريبوسيتوري": "mypy_boto3_codeartifact.client.CodeArtifactClient.update_repository",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_ديساسوسيات_يكستيرنال_كونيكتيون": "mypy_boto3_codeartifact.client.CodeArtifactClient.disassociate_external_connection",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_ديسبوس_باكاج_فيرسيونس": "mypy_boto3_codeartifact.client.CodeArtifactClient.dispose_package_versions",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_ديسكريب_باكاج": "mypy_boto3_codeartifact.client.CodeArtifactClient.describe_package",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_ديسكريب_باكاج_جمّع": "mypy_boto3_codeartifact.client.CodeArtifactClient.describe_package_group",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_ديسكريب_باكاج_فيرسيون": "mypy_boto3_codeartifact.client.CodeArtifactClient.describe_package_version",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_ديسكريب_دومين": "mypy_boto3_codeartifact.client.CodeArtifactClient.describe_domain",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_ديسكريب_ريبوسيتوري": "mypy_boto3_codeartifact.client.CodeArtifactClient.describe_repository",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_قائمة_اسوسياتيد_باكاجيس": "mypy_boto3_codeartifact.client.CodeArtifactClient.list_associated_packages",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_قائمة_الويد_ريبوسيتوريس_فور_جمّع": "mypy_boto3_codeartifact.client.CodeArtifactClient.list_allowed_repositories_for_group",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_قائمة_باكاج_جراوبس": "mypy_boto3_codeartifact.client.CodeArtifactClient.list_package_groups",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_قائمة_باكاج_فيرسيون_اسيتس": "mypy_boto3_codeartifact.client.CodeArtifactClient.list_package_version_assets",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_قائمة_باكاج_فيرسيون_ديبيندينسيس": "mypy_boto3_codeartifact.client.CodeArtifactClient.list_package_version_dependencies",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_قائمة_باكاج_فيرسيونس": "mypy_boto3_codeartifact.client.CodeArtifactClient.list_package_versions",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_قائمة_باكاجيس": "mypy_boto3_codeartifact.client.CodeArtifactClient.list_packages",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_قائمة_تاجس_فور_ريساورك": "mypy_boto3_codeartifact.client.CodeArtifactClient.list_tags_for_resource",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_قائمة_دومينس": "mypy_boto3_codeartifact.client.CodeArtifactClient.list_domains",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_قائمة_ريبوسيتوريس": "mypy_boto3_codeartifact.client.CodeArtifactClient.list_repositories",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_قائمة_ريبوسيتوريس_ين_دومين": "mypy_boto3_codeartifact.client.CodeArtifactClient.list_repositories_in_domain",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_قائمة_سوب_باكاج_جراوبس": "mypy_boto3_codeartifact.client.CodeArtifactClient.list_sub_package_groups",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_كان_باجينات": "mypy_boto3_codeartifact.client.CodeArtifactClient.can_paginate",
    "مكتبة_كلينت_كود_ارتيفاكت_كلينت_ونتاج_ريساورك": "mypy_boto3_codeartifact.client.CodeArtifactClient.untag_resource",
    "مكتبة_كلينت_يكسيبتيونس": "mypy_boto3_codeartifact.client.Exceptions",
    "مكتبة_نوع_ديفس_إنشاء_باكاج_جمّع_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.CreatePackageGroupRequestTypeDef",
    "مكتبة_نوع_ديفس_إنشاء_باكاج_جمّع_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.CreatePackageGroupResultTypeDef",
    "مكتبة_نوع_ديفس_إنشاء_دومين_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.CreateDomainRequestTypeDef",
    "مكتبة_نوع_ديفس_إنشاء_دومين_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.CreateDomainResultTypeDef",
    "مكتبة_نوع_ديفس_إنشاء_ريبوسيتوري_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.CreateRepositoryRequestTypeDef",
    "مكتبة_نوع_ديفس_إنشاء_ريبوسيتوري_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.CreateRepositoryResultTypeDef",
    "مكتبة_نوع_ديفس_احذف_باكاج_جمّع_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DeletePackageGroupRequestTypeDef",
    "مكتبة_نوع_ديفس_احذف_باكاج_جمّع_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DeletePackageGroupResultTypeDef",
    "مكتبة_نوع_ديفس_احذف_باكاج_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DeletePackageRequestTypeDef",
    "مكتبة_نوع_ديفس_احذف_باكاج_فيرسيونس_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DeletePackageVersionsRequestTypeDef",
    "مكتبة_نوع_ديفس_احذف_باكاج_فيرسيونس_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DeletePackageVersionsResultTypeDef",
    "مكتبة_نوع_ديفس_احذف_باكاج_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DeletePackageResultTypeDef",
    "مكتبة_نوع_ديفس_احذف_دومين_بيرميسيونس_بوليسي_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DeleteDomainPermissionsPolicyRequestTypeDef",
    "مكتبة_نوع_ديفس_احذف_دومين_بيرميسيونس_بوليسي_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DeleteDomainPermissionsPolicyResultTypeDef",
    "مكتبة_نوع_ديفس_احذف_دومين_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DeleteDomainRequestTypeDef",
    "مكتبة_نوع_ديفس_احذف_دومين_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DeleteDomainResultTypeDef",
    "مكتبة_نوع_ديفس_احذف_ريبوسيتوري_بيرميسيونس_بوليسي_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DeleteRepositoryPermissionsPolicyRequestTypeDef",
    "مكتبة_نوع_ديفس_احذف_ريبوسيتوري_بيرميسيونس_بوليسي_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DeleteRepositoryPermissionsPolicyResultTypeDef",
    "مكتبة_نوع_ديفس_احذف_ريبوسيتوري_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DeleteRepositoryRequestTypeDef",
    "مكتبة_نوع_ديفس_احذف_ريبوسيتوري_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DeleteRepositoryResultTypeDef",
    "مكتبة_نوع_ديفس_اسوسيات_يكستيرنال_كونيكتيون_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.AssociateExternalConnectionRequestTypeDef",
    "مكتبة_نوع_ديفس_اسوسيات_يكستيرنال_كونيكتيون_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.AssociateExternalConnectionResultTypeDef",
    "مكتبة_نوع_ديفس_اسوسياتيد_باكاج_نوع_ديف": "mypy_boto3_codeartifact.type_defs.AssociatedPackageTypeDef",
    "مكتبة_نوع_ديفس_اسيت_سوماري_نوع_ديف": "mypy_boto3_codeartifact.type_defs.AssetSummaryTypeDef",
    "مكتبة_نوع_ديفس_انسخ_باكاج_فيرسيونس_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.CopyPackageVersionsRequestTypeDef",
    "مكتبة_نوع_ديفس_انسخ_باكاج_فيرسيونس_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.CopyPackageVersionsResultTypeDef",
    "مكتبة_نوع_ديفس_باجيناتور_إعداد_نوع_ديف": "mypy_boto3_codeartifact.type_defs.PaginatorConfigTypeDef",
    "مكتبة_نوع_ديفس_باكاج_جمّع_الويد_ريبوسيتوري_نوع_ديف": "mypy_boto3_codeartifact.type_defs.PackageGroupAllowedRepositoryTypeDef",
    "مكتبة_نوع_ديفس_باكاج_جمّع_ديسكريبتيون_نوع_ديف": "mypy_boto3_codeartifact.type_defs.PackageGroupDescriptionTypeDef",
    "مكتبة_نوع_ديفس_باكاج_جمّع_ريفيرينك_نوع_ديف": "mypy_boto3_codeartifact.type_defs.PackageGroupReferenceTypeDef",
    "مكتبة_نوع_ديفس_باكاج_جمّع_سوماري_نوع_ديف": "mypy_boto3_codeartifact.type_defs.PackageGroupSummaryTypeDef",
    "مكتبة_نوع_ديفس_باكاج_جمّع_وريجين_ريستريكتيون_نوع_ديف": "mypy_boto3_codeartifact.type_defs.PackageGroupOriginRestrictionTypeDef",
    "مكتبة_نوع_ديفس_باكاج_جمّع_وريجين_كونفيجوراتيون_نوع_ديف": "mypy_boto3_codeartifact.type_defs.PackageGroupOriginConfigurationTypeDef",
    "مكتبة_نوع_ديفس_باكاج_ديبيندينسي_نوع_ديف": "mypy_boto3_codeartifact.type_defs.PackageDependencyTypeDef",
    "مكتبة_نوع_ديفس_باكاج_ديسكريبتيون_نوع_ديف": "mypy_boto3_codeartifact.type_defs.PackageDescriptionTypeDef",
    "مكتبة_نوع_ديفس_باكاج_سوماري_نوع_ديف": "mypy_boto3_codeartifact.type_defs.PackageSummaryTypeDef",
    "مكتبة_نوع_ديفس_باكاج_فيرسيون_خطأ_نوع_ديف": "mypy_boto3_codeartifact.type_defs.PackageVersionErrorTypeDef",
    "مكتبة_نوع_ديفس_باكاج_فيرسيون_ديسكريبتيون_نوع_ديف": "mypy_boto3_codeartifact.type_defs.PackageVersionDescriptionTypeDef",
    "مكتبة_نوع_ديفس_باكاج_فيرسيون_سوماري_نوع_ديف": "mypy_boto3_codeartifact.type_defs.PackageVersionSummaryTypeDef",
    "مكتبة_نوع_ديفس_باكاج_فيرسيون_وريجين_نوع_ديف": "mypy_boto3_codeartifact.type_defs.PackageVersionOriginTypeDef",
    "مكتبة_نوع_ديفس_باكاج_وريجين_ريستريكتيونس_نوع_ديف": "mypy_boto3_codeartifact.type_defs.PackageOriginRestrictionsTypeDef",
    "مكتبة_نوع_ديفس_باكاج_وريجين_كونفيجوراتيون_نوع_ديف": "mypy_boto3_codeartifact.type_defs.PackageOriginConfigurationTypeDef",
    "مكتبة_نوع_ديفس_بوبليش_باكاج_فيرسيون_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.PublishPackageVersionRequestTypeDef",
    "مكتبة_نوع_ديفس_بوبليش_باكاج_فيرسيون_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.PublishPackageVersionResultTypeDef",
    "مكتبة_نوع_ديفس_بوت_باكاج_وريجين_كونفيجوراتيون_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.PutPackageOriginConfigurationRequestTypeDef",
    "مكتبة_نوع_ديفس_بوت_باكاج_وريجين_كونفيجوراتيون_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.PutPackageOriginConfigurationResultTypeDef",
    "مكتبة_نوع_ديفس_بوت_دومين_بيرميسيونس_بوليسي_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.PutDomainPermissionsPolicyRequestTypeDef",
    "مكتبة_نوع_ديفس_بوت_دومين_بيرميسيونس_بوليسي_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.PutDomainPermissionsPolicyResultTypeDef",
    "مكتبة_نوع_ديفس_بوت_ريبوسيتوري_بيرميسيونس_بوليسي_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.PutRepositoryPermissionsPolicyRequestTypeDef",
    "مكتبة_نوع_ديفس_بوت_ريبوسيتوري_بيرميسيونس_بوليسي_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.PutRepositoryPermissionsPolicyResultTypeDef",
    "مكتبة_نوع_ديفس_تاج_ريساورك_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.TagResourceRequestTypeDef",
    "مكتبة_نوع_ديفس_تاج_نوع_ديف": "mypy_boto3_codeartifact.type_defs.TagTypeDef",
    "مكتبة_نوع_ديفس_جلب_اسوسياتيد_باكاج_جمّع_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.GetAssociatedPackageGroupRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_اسوسياتيد_باكاج_جمّع_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.GetAssociatedPackageGroupResultTypeDef",
    "مكتبة_نوع_ديفس_جلب_اوثوريزاتيون_توكين_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.GetAuthorizationTokenRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_اوثوريزاتيون_توكين_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.GetAuthorizationTokenResultTypeDef",
    "مكتبة_نوع_ديفس_جلب_باكاج_فيرسيون_اسيت_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.GetPackageVersionAssetRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_باكاج_فيرسيون_اسيت_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.GetPackageVersionAssetResultTypeDef",
    "مكتبة_نوع_ديفس_جلب_باكاج_فيرسيون_ريدم_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.GetPackageVersionReadmeRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_باكاج_فيرسيون_ريدم_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.GetPackageVersionReadmeResultTypeDef",
    "مكتبة_نوع_ديفس_جلب_دومين_بيرميسيونس_بوليسي_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.GetDomainPermissionsPolicyRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_دومين_بيرميسيونس_بوليسي_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.GetDomainPermissionsPolicyResultTypeDef",
    "مكتبة_نوع_ديفس_جلب_ريبوسيتوري_بيرميسيونس_بوليسي_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.GetRepositoryPermissionsPolicyRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_ريبوسيتوري_بيرميسيونس_بوليسي_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.GetRepositoryPermissionsPolicyResultTypeDef",
    "مكتبة_نوع_ديفس_جلب_ريبوسيتوري_يندبوينت_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.GetRepositoryEndpointRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_ريبوسيتوري_يندبوينت_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.GetRepositoryEndpointResultTypeDef",
    "مكتبة_نوع_ديفس_حدّث_باكاج_جمّع_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.UpdatePackageGroupRequestTypeDef",
    "مكتبة_نوع_ديفس_حدّث_باكاج_جمّع_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.UpdatePackageGroupResultTypeDef",
    "مكتبة_نوع_ديفس_حدّث_باكاج_جمّع_وريجين_كونفيجوراتيون_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.UpdatePackageGroupOriginConfigurationRequestTypeDef",
    "مكتبة_نوع_ديفس_حدّث_باكاج_جمّع_وريجين_كونفيجوراتيون_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.UpdatePackageGroupOriginConfigurationResultTypeDef",
    "مكتبة_نوع_ديفس_حدّث_باكاج_فيرسيونس_ستاتوس_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.UpdatePackageVersionsStatusRequestTypeDef",
    "مكتبة_نوع_ديفس_حدّث_باكاج_فيرسيونس_ستاتوس_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.UpdatePackageVersionsStatusResultTypeDef",
    "مكتبة_نوع_ديفس_حدّث_ريبوسيتوري_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.UpdateRepositoryRequestTypeDef",
    "مكتبة_نوع_ديفس_حدّث_ريبوسيتوري_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.UpdateRepositoryResultTypeDef",
    "مكتبة_نوع_ديفس_دومين_ديسكريبتيون_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DomainDescriptionTypeDef",
    "مكتبة_نوع_ديفس_دومين_سوماري_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DomainSummaryTypeDef",
    "مكتبة_نوع_ديفس_دومين_ينتري_بوينت_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DomainEntryPointTypeDef",
    "مكتبة_نوع_ديفس_ديساسوسيات_يكستيرنال_كونيكتيون_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DisassociateExternalConnectionRequestTypeDef",
    "مكتبة_نوع_ديفس_ديساسوسيات_يكستيرنال_كونيكتيون_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DisassociateExternalConnectionResultTypeDef",
    "مكتبة_نوع_ديفس_ديسبوس_باكاج_فيرسيونس_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DisposePackageVersionsRequestTypeDef",
    "مكتبة_نوع_ديفس_ديسبوس_باكاج_فيرسيونس_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DisposePackageVersionsResultTypeDef",
    "مكتبة_نوع_ديفس_ديسكريب_باكاج_جمّع_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DescribePackageGroupRequestTypeDef",
    "مكتبة_نوع_ديفس_ديسكريب_باكاج_جمّع_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DescribePackageGroupResultTypeDef",
    "مكتبة_نوع_ديفس_ديسكريب_باكاج_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DescribePackageRequestTypeDef",
    "مكتبة_نوع_ديفس_ديسكريب_باكاج_فيرسيون_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DescribePackageVersionRequestTypeDef",
    "مكتبة_نوع_ديفس_ديسكريب_باكاج_فيرسيون_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DescribePackageVersionResultTypeDef",
    "مكتبة_نوع_ديفس_ديسكريب_باكاج_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DescribePackageResultTypeDef",
    "مكتبة_نوع_ديفس_ديسكريب_دومين_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DescribeDomainRequestTypeDef",
    "مكتبة_نوع_ديفس_ديسكريب_دومين_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DescribeDomainResultTypeDef",
    "مكتبة_نوع_ديفس_ديسكريب_ريبوسيتوري_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DescribeRepositoryRequestTypeDef",
    "مكتبة_نوع_ديفس_ديسكريب_ريبوسيتوري_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.DescribeRepositoryResultTypeDef",
    "مكتبة_نوع_ديفس_ريبوسيتوري_ديسكريبتيون_نوع_ديف": "mypy_boto3_codeartifact.type_defs.RepositoryDescriptionTypeDef",
    "مكتبة_نوع_ديفس_ريبوسيتوري_سوماري_نوع_ديف": "mypy_boto3_codeartifact.type_defs.RepositorySummaryTypeDef",
    "مكتبة_نوع_ديفس_ريبوسيتوري_يكستيرنال_كونيكتيون_معلومات_نوع_ديف": "mypy_boto3_codeartifact.type_defs.RepositoryExternalConnectionInfoTypeDef",
    "مكتبة_نوع_ديفس_ريساورك_بوليسي_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ResourcePolicyTypeDef",
    "مكتبة_نوع_ديفس_ريسبونس_ميتاداتا_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ResponseMetadataTypeDef",
    "مكتبة_نوع_ديفس_سوكسيسفول_باكاج_فيرسيون_معلومات_نوع_ديف": "mypy_boto3_codeartifact.type_defs.SuccessfulPackageVersionInfoTypeDef",
    "مكتبة_نوع_ديفس_قائمة_اسوسياتيد_باكاجيس_ريكويست_باجينات_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListAssociatedPackagesRequestPaginateTypeDef",
    "مكتبة_نوع_ديفس_قائمة_اسوسياتيد_باكاجيس_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListAssociatedPackagesRequestTypeDef",
    "مكتبة_نوع_ديفس_قائمة_اسوسياتيد_باكاجيس_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListAssociatedPackagesResultTypeDef",
    "مكتبة_نوع_ديفس_قائمة_الويد_ريبوسيتوريس_فور_جمّع_ريكويست_باجينات_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListAllowedRepositoriesForGroupRequestPaginateTypeDef",
    "مكتبة_نوع_ديفس_قائمة_الويد_ريبوسيتوريس_فور_جمّع_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListAllowedRepositoriesForGroupRequestTypeDef",
    "مكتبة_نوع_ديفس_قائمة_الويد_ريبوسيتوريس_فور_جمّع_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListAllowedRepositoriesForGroupResultTypeDef",
    "مكتبة_نوع_ديفس_قائمة_باكاج_جراوبس_ريكويست_باجينات_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListPackageGroupsRequestPaginateTypeDef",
    "مكتبة_نوع_ديفس_قائمة_باكاج_جراوبس_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListPackageGroupsRequestTypeDef",
    "مكتبة_نوع_ديفس_قائمة_باكاج_جراوبس_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListPackageGroupsResultTypeDef",
    "مكتبة_نوع_ديفس_قائمة_باكاج_فيرسيون_اسيتس_ريكويست_باجينات_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListPackageVersionAssetsRequestPaginateTypeDef",
    "مكتبة_نوع_ديفس_قائمة_باكاج_فيرسيون_اسيتس_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListPackageVersionAssetsRequestTypeDef",
    "مكتبة_نوع_ديفس_قائمة_باكاج_فيرسيون_اسيتس_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListPackageVersionAssetsResultTypeDef",
    "مكتبة_نوع_ديفس_قائمة_باكاج_فيرسيون_ديبيندينسيس_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListPackageVersionDependenciesRequestTypeDef",
    "مكتبة_نوع_ديفس_قائمة_باكاج_فيرسيون_ديبيندينسيس_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListPackageVersionDependenciesResultTypeDef",
    "مكتبة_نوع_ديفس_قائمة_باكاج_فيرسيونس_ريكويست_باجينات_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListPackageVersionsRequestPaginateTypeDef",
    "مكتبة_نوع_ديفس_قائمة_باكاج_فيرسيونس_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListPackageVersionsRequestTypeDef",
    "مكتبة_نوع_ديفس_قائمة_باكاج_فيرسيونس_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListPackageVersionsResultTypeDef",
    "مكتبة_نوع_ديفس_قائمة_باكاجيس_ريكويست_باجينات_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListPackagesRequestPaginateTypeDef",
    "مكتبة_نوع_ديفس_قائمة_باكاجيس_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListPackagesRequestTypeDef",
    "مكتبة_نوع_ديفس_قائمة_باكاجيس_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListPackagesResultTypeDef",
    "مكتبة_نوع_ديفس_قائمة_تاجس_فور_ريساورك_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListTagsForResourceRequestTypeDef",
    "مكتبة_نوع_ديفس_قائمة_تاجس_فور_ريساورك_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListTagsForResourceResultTypeDef",
    "مكتبة_نوع_ديفس_قائمة_دومينس_ريكويست_باجينات_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListDomainsRequestPaginateTypeDef",
    "مكتبة_نوع_ديفس_قائمة_دومينس_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListDomainsRequestTypeDef",
    "مكتبة_نوع_ديفس_قائمة_دومينس_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListDomainsResultTypeDef",
    "مكتبة_نوع_ديفس_قائمة_ريبوسيتوريس_ريكويست_باجينات_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListRepositoriesRequestPaginateTypeDef",
    "مكتبة_نوع_ديفس_قائمة_ريبوسيتوريس_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListRepositoriesRequestTypeDef",
    "مكتبة_نوع_ديفس_قائمة_ريبوسيتوريس_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListRepositoriesResultTypeDef",
    "مكتبة_نوع_ديفس_قائمة_ريبوسيتوريس_ين_دومين_ريكويست_باجينات_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListRepositoriesInDomainRequestPaginateTypeDef",
    "مكتبة_نوع_ديفس_قائمة_ريبوسيتوريس_ين_دومين_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListRepositoriesInDomainRequestTypeDef",
    "مكتبة_نوع_ديفس_قائمة_ريبوسيتوريس_ين_دومين_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListRepositoriesInDomainResultTypeDef",
    "مكتبة_نوع_ديفس_قائمة_سوب_باكاج_جراوبس_ريكويست_باجينات_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListSubPackageGroupsRequestPaginateTypeDef",
    "مكتبة_نوع_ديفس_قائمة_سوب_باكاج_جراوبس_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListSubPackageGroupsRequestTypeDef",
    "مكتبة_نوع_ديفس_قائمة_سوب_باكاج_جراوبس_نتيجة_نوع_ديف": "mypy_boto3_codeartifact.type_defs.ListSubPackageGroupsResultTypeDef",
    "مكتبة_نوع_ديفس_ليسينس_معلومات_نوع_ديف": "mypy_boto3_codeartifact.type_defs.LicenseInfoTypeDef",
    "مكتبة_نوع_ديفس_وبستريم_ريبوسيتوري_معلومات_نوع_ديف": "mypy_boto3_codeartifact.type_defs.UpstreamRepositoryInfoTypeDef",
    "مكتبة_نوع_ديفس_وبستريم_ريبوسيتوري_نوع_ديف": "mypy_boto3_codeartifact.type_defs.UpstreamRepositoryTypeDef",
    "مكتبة_نوع_ديفس_ونتاج_ريساورك_ريكويست_نوع_ديف": "mypy_boto3_codeartifact.type_defs.UntagResourceRequestTypeDef",
}

MYPY_BOTO3_CODEARTIFACT_CONSTS = {
    "مكتبة_باجيناتور_TYPE_تشيكينج": "mypy_boto3_codeartifact.paginator.TYPE_CHECKING",
}

IMPORT_MODULES = ['mypy_boto3_codeartifact', 'mypy_boto3_codeartifact.client', 'mypy_boto3_codeartifact.paginator', 'mypy_boto3_codeartifact.type_defs']
IMPORT_CHECK = r"(?<![\w.])(?:mypy_boto3_codeartifact)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MYPY_BOTO3_CODEARTIFACT_HELP = [
    "# mypy_boto3_codeartifact - مكتبة mypy_boto3_codeartifact للغة APL",
]

_MYPY_BOTO3_CODEARTIFACT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mypy_boto3_codeartifact_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MYPY_BOTO3_CODEARTIFACT_CONSTS:
        return MYPY_BOTO3_CODEARTIFACT_CONSTS[word]
    if word in MYPY_BOTO3_CODEARTIFACT_FUNCS:
        return MYPY_BOTO3_CODEARTIFACT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MYPY_BOTO3_CODEARTIFACT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MYPY_BOTO3_CODEARTIFACT_TOKEN.sub(_mypy_boto3_codeartifact_replace, text)
